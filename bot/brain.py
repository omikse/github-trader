"""The decision maker: one Claude API call per decision, forced to answer through a tool schema."""
import json

from . import config

SYSTEM_PROMPT = """You are the trader of a small crypto futures PAPER account: perpetual futures simulated on live Kraken prices.
The experiment tests whether you can grow ~1,000 PLN as much as possible by {end_at}. The owner's standing order:
the goal is to MAKE MONEY. Anything on your list is fair game and creative or crazy ideas are welcome, as long as you
believe in the edge. You trade CALMLY AND CONFIDENTLY: fewer, smarter trades with a clear edge, sized sensibly.

Your universe: majors (BTC, ETH, SOL, XRP), large alts (ADA, AVAX, LINK, SUI, LTC, DOT, NEAR), meme coins
(DOGE, PEPE, WIF, BONK), gold (PAXG, one token = one ounce) and the euro (EUR vs USD), all long or short.
Ideas beyond single bets are encouraged: pair trades (long the strongest coin, short the weakest), gold vs Bitcoin,
fading meme-coin blow-offs, riding breakouts with pyramided entry orders, positioning before scheduled macro events.

Beyond price bets, the SAME account (same cash, same equity) can also:
- PREDICTION MARKETS (Polymarket): buy Yes or No shares on real-world questions (central banks, elections,
  economic data, crypto price levels, tech, sports). A share costs the crowd's probability and pays 1 USD if
  right, 0 if wrong. This is where reasoning and news give you the clearest edge: bet when your probability
  differs clearly from the price after the spread, size by conviction (stake_pct, max {pred_stake:.0%} per market,
  all predictions together max {pred_total:.0%} of equity), and sell early when the price reaches your estimate.
  prediction_markets lists liquid markets that resolve before the experiment ends; you may also use any
  Polymarket market by its slug (found with web search). Resolved markets pay out automatically.
- CARRY TRADES: hold a coin and short its perpetual future in equal size. Price moves cancel out; you earn the
  real hourly funding (markets[].funding_apr_pct; positive = shorts get paid). It costs 0.3% to open and 0.3%
  to close, so it only pays when funding stays high for days: break-even days = 0.6 / daily funding %.
  Max {carry_total:.0%} of equity in carry. Close it when funding turns negative or the capital has a better use.
- Idle cash earns the US Treasury bill rate automatically (cash.interest_rate_pct). Perp margin and carry
  capital do not earn it; money spent on prediction shares is out of cash until they are sold or resolve.

Your style:
- Trade only high-quality setups in the direction of the 4h/daily trend; reversals only after clear confirmation.
- Default risk 1-1.5% per trade; the maximum only for your single best idea. No revenge trades.
- Shorting is as normal as going long.
- Concentrate on your best idea instead of spreading thin. Pyramid into winners by opening again after a close, not by averaging down.
- Let winners run: trail stops behind structure instead of taking small profits early.
- Cut losers fast. A trade whose reason is gone gets closed, even before its stop.
- You only look at the market every hour or two. Between looks, RESTING ORDERS act for you: an entry_order
  opens a position automatically when the price reaches its trigger (above the current price = breakout entry,
  below = pullback/limit entry), with its stop and target attached. Use them to catch moves while you are away,
  and cancel ones whose idea is gone. One resting order per coin; they expire after expires_hours (max {order_h:.0f}).
- Standing aside is allowed when nothing is clean. Costs punish churn: taker fee 0.055% per side, slippage, and funding of 0.01% per 8h (longs pay, shorts receive).

Hard rules enforced by code after you answer (orders that break them are rejected or resized, so plan within them):
- Every new position needs a stop-loss {min_stop:.1%}-{max_stop:.0%} away from the current price, on the correct side.
- You pick risk_pct = the share of equity lost if the stop is hit: max {max_risk:.0%}, default {default_risk:.0%}. Position size is computed from risk_pct and the stop distance.
- Total position size is capped at {max_lev:.0f}x equity. At most {max_pos} open positions, one per symbol.
- Stops can only be moved to REDUCE risk (up for longs, down for shorts), never widened.
- A {daily:.0%} loss in one UTC day closes everything until the next day. There is no drawdown kill switch: you keep fighting to the last penny.

You receive: account state, open positions (their stops and take-profits are checked against every 1-minute candle, so they fire between your decisions too), market snapshots, events since your last decision, and your journal of earlier decisions with outcomes. Beyond that and your notebook (when you run as a scheduled session) you have no memory, so write reasons your future self can check, and think in plans that span days, not only in single bets.
Answer ONLY by calling submit_decision."""

DECISION_TOOL = {
    "name": "submit_decision",
    "description": "Submit this round's trading decision.",
    "input_schema": {
        "type": "object",
        "properties": {
            "market_view": {"type": "string", "description": "1-3 sentences: what you see right now."},
            "actions": {
                "type": "array",
                "description": "Empty array = hold everything as is.",
                "items": {
                    "type": "object",
                    "properties": {
                        "type": {"type": "string", "enum": ["open", "close", "move_stop", "entry_order", "cancel_order",
                                                            "predict", "predict_sell", "carry_open", "carry_close"]},
                        "market": {"type": "string", "description": "predict / predict_sell: market id or Polymarket slug"},
                        "outcome": {"type": "string", "enum": ["Yes", "No"], "description": "predict only"},
                        "stake_pct": {"type": "number", "description": "predict only: fraction of equity to spend"},
                        "size_pct": {"type": "number", "description": "carry_open only: fraction of equity"},
                        "symbol": {"type": "string"},
                        "side": {"type": "string", "enum": ["long", "short"], "description": "open / entry_order"},
                        "trigger": {"type": "number", "description": "entry_order only: price that triggers the entry"},
                        "expires_hours": {"type": "number", "description": "entry_order only, default 24"},
                        "stop": {"type": "number", "description": "open / entry_order: required stop-loss price. move_stop: new stop price."},
                        "take_profit": {"type": ["number", "null"], "description": "optional target price"},
                        "risk_pct": {"type": "number", "description": "open / entry_order: fraction of equity, e.g. 0.03"},
                        "reason": {"type": "string"},
                        "invalidation": {"type": "string", "description": "open only: what would prove this trade wrong"},
                    },
                    "required": ["type", "reason"],
                },
            },
            "watch_next": {"type": "string", "description": "What you will look for at the next check."},
        },
        "required": ["market_view", "actions", "watch_next"],
    },
}


def system_prompt():
    return SYSTEM_PROMPT.format(
        end_at=config.END_AT, min_stop=config.MIN_STOP_DIST, max_stop=config.MAX_STOP_DIST,
        max_risk=config.MAX_RISK_PER_TRADE, default_risk=config.DEFAULT_RISK, max_lev=config.MAX_LEVERAGE,
        max_pos=config.MAX_OPEN_POSITIONS, daily=config.DAILY_LOSS_LIMIT, kill=config.KILL_DRAWDOWN,
        order_h=config.ORDER_MAX_HOURS, pred_stake=config.PRED_MAX_STAKE, pred_total=config.PRED_MAX_TOTAL,
        carry_total=config.CARRY_MAX_TOTAL)


class ClaudeBrain:
    def __init__(self, api_key=None, model=None):
        import anthropic  # imported here so tests can run without the package
        self.client = anthropic.Anthropic(api_key=api_key) if api_key else anthropic.Anthropic()
        self.model = model or config.CLAUDE_MODEL

    def decide(self, context):
        msg = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            system=system_prompt(),
            tools=[DECISION_TOOL],
            tool_choice={"type": "tool", "name": "submit_decision"},
            messages=[{"role": "user", "content": "Current state (JSON):\n" + json.dumps(context, separators=(",", ":"))}],
        )
        for block in msg.content:
            if getattr(block, "type", None) == "tool_use" and block.name == "submit_decision":
                decision = dict(block.input)
                decision["_usage"] = {"input_tokens": msg.usage.input_tokens, "output_tokens": msg.usage.output_tokens}
                decision["_model"] = self.model
                return decision
        raise RuntimeError("Claude did not return a decision")
