# Designing a game people genuinely enjoy

Use this guide when the user asks for an exciting game, says their game feels boring, wants players to keep coming back, needs a better progression system, or asks how to make money from a game. The game director owns the intended experience, the gameplay designer owns the rules, the programmer owns implementation, a games user researcher validates the experience, and an economy designer owns sustainable player-facing value. One agent can adopt several of these professional responsibilities.

Read the relevant part of this guide, [game development expert guide](experts/games.md), [game art](art-styles.md) and [UI styles](ui-styles.md). Inspect the actual project and engine first. If the user asks for a full game concept, design an original playable experience. If the user asks for a narrower change, preserve their existing design pillars and change the systems that actually contribute to the problem.

## Interpret the user's ordinary words

| The user says | Translate into professional game-design choices | Test the experience |
|---|---|---|
| "Make it fun" | Player fantasy, core loop, player agency, clear goals, game feel, mastery and pacing | Can someone from the target audience understand the activity, enjoy the interaction and explain why they would repeat it? |
| "Make it addictive" / "People should keep playing" | Voluntary replayability, meaningful progression, welcoming re-entry, interesting choices, variety and social fun | Observe whether people choose to return, ask why, and monitor enjoyment and fatigue alongside retention. |
| "There's nothing to do" / "It's dead" | Activity density, optional encounters, environmental storytelling, goals, responsive NPCs, varied traversal | Play a route and record meaningful decisions, interesting discoveries and stretches with nothing relevant to do. |
| "The combat just doesn't hit" | Impact feedback, readable attack telegraphs, input latency, animation timing, knockback, camera and audio | Test a representative battle from both sides. Can a player identify impact, damage, danger and recovery? |
| "It feels too easy / too hard" | Difficulty curve, challenge-skill balance, readability, fail states, checkpoint placement, accessibility settings | Observe where different skill levels struggle, learn and recover. |
| "Everything's just grinding" | Repetition without new decisions, slow progression, sources and sinks, time-to-reward, sidegrades | Track actions and time to meaningful milestones, including free play and alternate strategies. |
| "Show players what to do" | First-time user experience (FTUE), contextual guidance, signposting, affordances, objective clarity | A fresh player independently completes the first complete loop and understands the next goal. |
| "Give players something worth buying" | Value proposition, cosmetic personalization, optional expansions or services, transparent purchase UX | Confirm players can understand the item, real cost, entitlement and optional nature before choosing. |
| "My game needs more content" | Content variety, systemic interactions, handcrafted encounters, replayability, unlocks and achievable production scope | Prototype a representative section and see whether additional variations improve decisions, atmosphere or mastery. |
| "It's unfair if someone spends money" | Competitive integrity, pay-to-win risk, matchmaking fairness, earnable equivalents and cosmetic alternatives | Compare paid and unpaid players in realistic progression and competition scenarios. |
| "Why are people leaving?" | Player journey, funnel drop-off, device performance, usability barriers, content mismatch and cohort retention | Investigate observations and actual data to distinguish quitting after completion from frustration, disconnection or boredom. |

## What makes a game fun?

Different games satisfy different motivations. A cozy gardening game, a horror game, a difficult platformer and a carefully authored story can all create valuable experiences. Identify the audience, intended emotion, and the kinds of decisions and actions that suit the game. Use the following research frameworks as lenses to develop hypotheses and test them.

### Player fantasy and design pillars

The **player fantasy** is what the player imagines being or doing in the game. Define the desired experience in one short sentence, e.g. "I am a resourceful airship mechanic exploring strange floating islands, making clever repairs and collecting stories." Design pillars are a few specific priorities that help make decisions about scope and quality, such as tactile machinery, rewarding exploration and creative expression. A pillar should affect the rules or presentation. If any proposed mechanic conflicts with an important pillar, discuss its cost or adjust it.

Start with experience, work backwards to possible mechanics, then play to see whether the intended experience emerged. Hunicke, LeBlanc and Zubek's MDA framework distinguishes **mechanics** (rules and components), **dynamics** (the behavior formed when those systems and players interact), and **aesthetics** (the resulting experience). In MDA, aesthetics includes emotions and ways of enjoying play. [MDA, 2004](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).

```mermaid
flowchart LR
    M[Mechanics: steam pressure, valves, heat] --> D[Dynamics: balance risk, repair and explore]
    D --> A[Aesthetics: tinkering, discovery, tension]
    A -. design intent .-> M
```

The enjoyment categories adapted from MDA provide a useful vocabulary. Select several that support the design pillars.

| Desired experience | Concrete ways to evoke it | What can go wrong |
|---|---|---|
| Sensory pleasure | Tactile controls, coherent sound, fluid animation, exciting motion, striking scenery | Visual noise or intensity makes important actions hard to read. |
| Fantasy | Embody a memorable role with consistent world rules, tools and capabilities | Impressive scenery provides little interaction. |
| Story | Stakes, consequences, memorable characters, world details and pacing | Dialogue interrupts interesting play, or choices feel meaningless. |
| Challenge | Fair hazards, mastery, readable opponents, expressive mechanics, tactical decisions | Unpredictable penalties, inaccessible inputs or arbitrary difficulty. |
| Fellowship | Complementary roles, trade, shared objectives or creative play together | Forced interdependence, exclusion, griefing or long waits. |
| Discovery | Surprising locations, secrets, alternate approaches and mechanics learned through exploration | Secrets require guesswork, or travel feels padded. |
| Expression | Custom builds, decoration, personalization and flexible ways to solve tasks | Choices are superficial or one dominant option crowds them out. |
| Relaxation and pastime | Calming ritual, satisfying routine, a forgiving pace or low-stakes tinkering | Unwanted interruptions or time pressure undermine the mood. |

### Autonomy, competence and connection

Self-determination research on digital games associates enjoyment and continued play with a sense of autonomy, competence and relatedness. Use these as practical design hypotheses suited to the target audience. [Ryan, Rigby and Przybylski, 2006](https://selfdeterminationtheory.org/SDT/documents/2006_RyanRigbyPrzybylski_MandE.pdf).

- **Autonomy (agency)** means a player feels their decisions matter. Let them choose approaches that suit the fantasy, convey their consequences, and allow experimentation and recovery when appropriate.
- **Competence (mastery)** means increasing control and understanding feels rewarding. Provide learnable mechanics, consistent rules, feedback and opportunities to apply previously learned skills in new ways.
- **Relatedness (connection)** means feeling connected to people, characters or a community. Design optional social interaction, ways to make meaningful contributions, respectful co-op and tools for safe participation.

An authored puzzle can offer agency through reasoning about clues, even if it has one solution. A sandbox can emphasize expressive freedom. A competitive game can make rules predictable and support an improving player's skill without awarding purchasable power. Choose the interpretation that suits the project rather than adding every possible motivator.

### Challenge, accessibility and flow

**Flow** describes concentrated engagement. The GameFlow framework applies concepts of attention, skill, challenge, feedback, control and social experience to games. [Sweetser and Wyeth, 2005](https://doi.org/10.1145/1077246.1077253).

Use the [genre-specific GameFlow follow-up](https://ojs.aut.ac.nz/journal-of-creative-technologies/index.php/JCT/article/view/16) as an example of turning a general principle into a test. In a real-time strategy game, assess whether players can see a resource shortage and act before a production queue stalls. In a quiet exploration game, check whether a landmark can guide the next choice without an intrusive prompt. Ask players what they thought would happen, then compare it to what they actually did. A heuristic cannot substitute for playing.

```text
                         Player skill
                     Low        Medium       High
Challenge    High    Overload   Overload     Matched
             Medium  Overload   Matched      Boredom
             Low     Matched    Boredom      Boredom

Illustrative relationship between challenge and skill.
Actual experience depends on ability and desired mood.
```

- Calibrate the task demand to the intended player. Include easy opportunities to learn, a controlled increase in complexity, and room to demonstrate mastery. A relaxing audience may intentionally prefer lower demands. A horror audience may want vulnerability.
- Teach a new mechanic in a safe situation, combine it with known mechanics, then test the combination. Change one important challenge variable at a time during tuning.
- Distinguish mastery challenges from barriers such as unreadable warnings, small touch targets, excessive input speed, missing subtitles or reliance on color alone. Offer helpful assist or difficulty variables (e.g. timing, aiming, damage, puzzle hints) where appropriate to the game's modes. Explain settings and test with players who need them. [Xbox Accessibility Guidelines: difficulty](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/108) and [full guidelines](https://learn.microsoft.com/gaming/accessibility/guidelines).
- Make failure legible. The player should be able to understand the rules and plan an alternative. Checkpoints, fast retry, healing choices and alternatives can reduce frustrating downtime. Some genres deliberately use high stakes, so select costs consistent with their promise.
- Alternate tension and release. A dense sequence of encounters may need time to assess, prepare, enjoy a view, converse or recover before the next peak.

**Design example:** an exploration game teaches a compass interaction in a familiar village, adds one landmark navigation challenge, then opens branching trails with different risks and rewards. The progressively less-guided route validates mastery. Track wayfinding errors and ask players what they believed the compass indicated.

### Moment-to-moment game feel

Game feel concerns how the player perceives control and feedback through interactions with the simulated world. Steve Swink's work examines control, space, and audiovisual polish in interactive systems. [Game Feel, 2009](https://www.routledge.com/Game-Feel/Swink/p/book/9780123743282).

```mermaid
flowchart LR
    I[Player input] --> R[Rules / simulation]
    R --> V[Animation, sound, visuals, UI]
    V --> P[Player perceives the outcome]
    P --> I
```

| Term | What the player sees or experiences | Practical tuning and verification |
|---|---|---|
| Input latency | Time from movement or button press to visible action | Measure input-to-response when possible and inspect frame pacing, input handling and animation dependencies. |
| Input buffer | A slightly early button press is remembered until the action can begin | Test a jump or attack pressed just before the allowed window, plus early inputs that should expire. |
| Coyote time | A platform jump remains available for a small grace window after leaving the ledge | Test the edges with different speeds and pick a grace period appropriate to the movement style. |
| Acceleration and deceleration | How quickly speed changes after input changes | Plot or compare trajectories and stopping distances while preserving intended weight. |
| Telegraph and anticipation | A wind-up pose, sound, marker or movement signals what will happen | Check whether a player can identify the cue and respond with the intended input. |
| Active and recovery phases | The moment an action takes effect, plus the time until a new action becomes available | Align animation, collision/hit detection and action rules. Verify interrupts and chained actions. |
| Hitstop | A very brief visual pause that accentuates a significant impact | Apply selectively. Verify game timing and networking remain coherent and the effect can be reduced if needed. |
| Knockback / recoil | Contact displaces the target or briefly moves a weapon | Set impulse/direction, response timing and caps. Inspect collision, feedback and player control. |
| Camera impulse | A short movement, framing change or shake conveys a physical event | Keep navigation and important combat cues readable and allow motion-sensitive players to reduce it. |
| VFX and audio cues | Particles, sparks, decals, animation accents and sound communicate contact or outcome | Use distinct cues for success, failure and danger, balanced against visual clutter and audio accessibility. |
| UI feedback | Resource counters, progress, cooldown and status changes mirror the game's actual state | Exercise normal, delayed, cancelled and failed actions. See [UI style atlas](ui-styles.md). |

For movement requests, record a repeatable playground test with start, stop, turn, jump, landing and collision. For combat, test miss, ordinary hit, critical hit, block, enemy telegraph, failed action and recovery. Vary one major tuning dimension, and compare before/after in the actual game. Allow distinct input accommodations and motion/flash options. Preserve the difference between physical groundedness, responsiveness and camera feel.

## Core loops, progression and replayability

The **core loop** is the repeated set of decisions and actions through which the main experience occurs. It describes what to do, why to do it, and how the next iteration builds on the last. Roblox's creator guidance distinguishes continuous interactions, the defining repeated actions and systems that advance play. Apply that structure as appropriate to the target genre. [Core loop design](https://create.roblox.com/docs/production/game-design/core-loops).

```mermaid
flowchart LR
    G[Goal: upgrade the airship] --> C[Choose a route and tools]
    C --> A[Explore and repair machinery]
    A --> F[Receive findings, feedback and resources]
    F --> P[Choose a new build or destination]
    P --> G
```

Think at three timescales.

| Scale | Example | Verify |
|---|---|---|
| Seconds: actions | Move, aim, jump, solve a small constraint, gather, place, steer. | Immediate interaction is responsive, understandable and satisfying. |
| Minutes: task or encounter | Race a circuit, complete a mission, solve a puzzle, build an object, survive a wave. | Repeating a task creates purposeful decisions, outcomes and opportunities to improve. |
| Sessions and beyond: metagame | Explore new regions, improve a build, learn tactics, complete a story, try a different path, collaborate. | Goals can evolve and players can stop at natural points and resume without penalties. |

**Progression** can be horizontal (different abilities, equipment, levels or tactics) or vertical (higher stats or power). An unlock may introduce a meaningful new choice. An achievement can recognize skill, expression or discovery. A narrative can advance without a currency or upgrade tree. **Replayability** arises when repeated play offers new discovery, varied situations, mastery or creative goals. Use procedural variation where it creates worthwhile choices, with authored rules that ensure validity and coherent pacing. Avoid excessive complexity and mandatory filler.

| Genre or intended experience | Example loop | Suitable design observations |
|---|---|---|
| Cozy / life sim | Tend garden → collect → decorate or help a neighbor → choose next project | Pleasant routine, clear planning, expression, freedom to stop. |
| Racing / vehicle sim | Drive → negotiate turns → finish → analyze and improve handling or line | Responsiveness, lap consistency, fair feedback, vehicle feel. |
| Action / shooter | Move and read threats → choose tactics → fight → regroup or advance | Readable encounters, aim/control quality, varied risk, short recovery. |
| RPG / adventure | Explore → solve or fight → earn story/resources → choose abilities or routes | Meaningful quests, interesting builds, varied destinations and encounter pacing. |
| Horror / survival | Observe → decide whether to risk resources → survive → regroup | Tension-release cadence, believable rules, readable dangers and vulnerability. |
| Puzzle / strategy | Understand a problem → plan → act → learn from result | Comprehensible systems, interesting dilemmas, different solutions or learning. |
| Sandbox / creation | Collect or choose tools → build → inspect/share → refine | Expressive range, tool usability, fast iteration, persistence. |
| Competitive / co-op | Form team or match → make skilled decisions → result → learn/rematch | Match fairness, role contribution, clear rules, moderation and useful feedback. |
| Narrative / exploration | Explore and interact → discover → connect events → advance or branch | Momentum, character interest, comprehension, appropriate completion rate. |

### Design a meaningful first session

**FTUE (first-time user experience)** introduces players to the game's purpose, controls and activities. Give a clear first goal that embodies the core loop, a successful meaningful action, feedback, and a preview of the next self-chosen goal. Use contextual prompts before the relevant action, keep guidance skippable or reviewable, and introduce complexity gradually. Measure what a new player understands, whether instructions are readable, and whether they act independently. [Roblox onboarding](https://create.roblox.com/docs/production/game-design/onboarding).

An original illustrative first session for a small airship-building game:

1. Spawn beside a damaged engine. Visible, audible cues signal the problem. The player is free to look and move.
2. Highlight its repair interaction when approached, showing the input icon matching their device.
3. Give them a short hands-on repair decision that shows the system's consequence.
4. Start the engine with satisfying feedback, then let them choose which of two nearby landmarks to explore.
5. Introduce upgrades only after the player understands what the ship does. Show future destinations in an optional map.
6. Save progress at a natural stopping point. Let returning players revisit hints and continue.

For live-service games, support asynchronous goals and welcoming re-entry: give returning players a useful summary of changed systems and accessible goals, allow users to take breaks, and base content cadence on sustainable production. For a finite narrative game, reaching a satisfying ending can be the desired outcome. Returning every day may have no relevance to that objective.

## Rewards and player economy

Start with value that improves the experience itself: skill mastery, unlocked possibilities, story, social appreciation or enjoyable cosmetics. Currency and XP (experience points) are optional tools. Add a reward when there is a clear player-facing benefit. Avoid rewards that distract from the main activity.

| Term | Meaning | Example (illustrative) |
|---|---|---|
| Source / faucet | A place resources enter the economy | A mission pays 90 credits. |
| Sink | A place resources permanently leave the economy | Fuel or an equipment purchase costs credits. |
| Exchange / transfer | Value moves between inventories or currencies | Two players trade materials. Check each wallet plus fees, if any. |
| Soft currency | Currency earned through ordinary play | Scrap collected from exploring. |
| Premium currency | Currency acquired with real money or through a store | Gems. Show pricing and actual purchasing value clearly if used. |
| XP curve | XP required to reach each level | The beginner level needs 100 XP, then 150 XP. |
| Resource inflation | Resource supply grows faster than meaningful demand, reducing purchasing value in an economy with pricing/markets | When rewards exceed useful demand, resources accumulate. Monitor distribution and demand. |
| Bottleneck | A resource or action that limits progress | Every upgrade needs a rare material unavailable after a mission. |
| Time-to-reward | Real active play needed for an enjoyable milestone | A new player earns a chosen cosmetic through several normal missions. |
| Drop table | A distribution for randomized gameplay rewards | A loot pool for a defeated enemy. Check probability and paths to desired items. |
| Sidegrade | An alternative with trade-offs instead of strictly greater power | A slower engine uses less fuel. |

```mermaid
flowchart LR
    E[Sources: mission rewards and salvage] --> W[Player wallet]
    W --> U[Sinks: fuel, cosmetics, chosen upgrades]
    U --> O[New play choices]
    O --> E
```

Maintain a simple balance sheet or simulation. For every resource, list its unit, starting balance, sources, sinks, eligibility, timing, repeatability, maximum/minimum constraints, and whether it is transferable. Reconcile this table against the actual code and game state. Calculate representative sequences for new, experienced and different play-style players. Examine variance and accessible routes as well as means. Roblox's economy events illustrate how to track wallet balances and resource flows. [Economy events](https://create.roblox.com/docs/production/analytics/economy-events).

Illustrative economy check, with no assumed actual project values:

| Per successful six-minute mission | Balance change |
|---|---:|
| Mission earnings (source) | +90 |
| Fuel (sink) | -15 |
| Expected repair cost (sink) | -10 |
| Net increase | +65 |

A player with 0 credits after entering a mission must be able to pay essential costs or have a fair way to recover. If a desired upgrade costs 240 credits and the modeled net is 65, four successful missions (~24 active minutes), less existing savings and other expenses, would fund the upgrade. This is a projection from hypothetical average outcomes. Verify realistic failed routes, variance, starting balance and transaction timing. Changing fuel or rewards alters both pacing and accessibility. Model the consequences before tuning.

Check economy failures: loss of connection mid-transaction, item purchases that can trigger twice, invalid resources, resets, migration of old saves, simultaneous trades or unlocks, and support/refund behavior. Use authoritative game-owned inventory and transaction logic and persistent state in the engine's existing architecture. For purchase handling, use the platform's sanctioned payment and receipt system with idempotent fulfillment (a repeated receipt produces exactly one grant).

## Monetization that respects players

Monetization is choosing how the developer earns revenue from a product that delivers value. Begin with the business goal, audience (including whether children play), platform, costs, development capacity and the actual game. A game can be free, paid, ad-supported or offer optional products. A complete enjoyable core experience and sustainable development should inform the business model.

| Model | Plain-English meaning | Appropriate fit and trade-offs |
|---|---|---|
| Premium / buy-to-play | Buy the complete game once | Finite or replayable indie/PC/console games with a simple purchase model. Requires convincing pre-purchase marketing and a complete product. |
| Demo plus full purchase | Try a representative sample before buying the full game | Allows players to evaluate the core experience. Avoid interrupting play unexpectedly and define transferable progress if supported. |
| DLC / expansion | Separately priced additional content | Substantial regions, stories or modes can justify production costs. Explain base game and expansion content. Avoid splitting matchmaking unnecessarily. |
| Cosmetic purchases | Optional items change appearance or expression | Strong fit for social or customizable experiences. Preserve gameplay fairness, show exactly what is being sold and make the preview useful. |
| Permanent entitlement / pass | A one-time purchase grants specified access or a feature | Cosmetic bundle, additional customization or access to a clearly defined optional feature. Keep promised benefits persistent. |
| Consumable item / developer product | A purchase that can be used or made again | If relevant, clearly state quantity, effect and the maximum. Maintain harmless no-payment routes to core functionality. Avoid engineering frustration to sell relief. |
| Season pass / battle pass | A collection of rewards accessed via a specified progression track | Suits ongoing supported games. Use realistic completion schedules, transparent dates and rewards, catch-up options, and a non-punitive free path. Consider permanent or archived passes to respect different play schedules. |
| Subscription | A disclosed recurring charge for ongoing value | Needs reliable ongoing support or benefits. Explain renewal, duration, cancellation and what happens to items afterward. |
| Advertising / sponsorship | Revenue from clearly identified ads or sponsor support | Only where platform and audience rules allow. Keep voluntary ads outside critical actions, offer a clear choice and frequency limits, and avoid using ads to reward randomized paid-style outcomes. |

Start with the model that supports the genre. Example: a standalone story-driven airship adventure uses a complete premium game and an optional later expansion. A free social building sandbox could offer fixed-price decorative sets and a private-world entitlement where supported. A skill-based multiplayer racer could sell driver customization and leave match performance independent of expenditure.

### Store design and purchase journeys

1. Make the shop discoverable from expected menus. Keep purchase prompts out of high-pressure gameplay moments and when the player is still learning controls.
2. Show the real price, currency, included items, any limitations, renewal or expiry, meaningful screenshots/previews and the purchase consequence before consent. Present cancel/dismiss clearly and treat controller focus and UI transitions as part of the purchase path.
3. Use current localized platform prices. Where virtual currencies are involved, explain real-money equivalent costs clearly and minimize unnecessary currency conversions or surplus bundles.
4. Use platform-authorized transaction flows. Confirm fulfillment from the platform's trusted receipt/entitlement system. Verify that cancelling, failure, rejoining, replayed receipt and restoration produce a consistent outcome. Give access to purchase history or support where available.
5. Design free-player progression, accessibility and competitive fairness before extra transactions. Verify that paying and non-paying users understand and enjoy the original game in their intended modes.

```mermaid
flowchart LR
    A[Discover an optional item] --> B[Preview benefits and full price]
    B --> C{Player explicitly chooses}
    C -->|Cancel| D[Return to previous game state]
    C -->|Confirm| E[Platform payment flow]
    E --> F{Verified receipt / entitlement}
    F -->|Success| G[Grant once and show confirmation]
    F -->|Pending or failure| H[Explain status and permit recovery]
```

Use a player-respecting approach to engagement and offers. Replace coercive timers, fake scarcity, loss-streak prompts, concealed costs, accidental-purchase controls and pay-to-win pressure with clear offers, useful previews, earnable alternatives and reasonable optional content. Prefer fixed-price known items over paid randomized products, especially in child-accessible games. The FTC's Epic Games enforcement describes the consequences of deceptive purchase controls and unauthorized billing. The EU Consumer Protection Cooperation Network's virtual-currency principles describe transparency and player protections including minors. Review current requirements for the game's affected regions with these sources as starting points. [FTC enforcement](https://www.ftc.gov/news-events/news/press-releases/2023/03/ftc-finalizes-order-requiring-fortnite-maker-epic-games-pay-245-million-tricking-users-making) · [EU CPC principles, 2025](https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en?filename=Key+principles+on+in-game+virtual+currencies.pdf).

### Platform-aware implementation

Check the current official requirements for distribution, payments, age-specific restrictions, advertising, random items, subscription terms, refunds and privacy. Engine and store are separate choices: Unreal, Unity or Godot can publish to several stores, with different billing interfaces. Propose the integration and test through a test environment. Live purchases, published prices and irreversible financial transactions require the user's authorization.

| Distribution channel | Official locations to consult |
|---|---|
| Roblox | [Passes](https://create.roblox.com/docs/production/monetization/passes), [repeatable developer products and receipts](https://create.roblox.com/docs/production/monetization/developer-products), [subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions), [regional pricing](https://create.roblox.com/docs/production/monetization/regional-pricing), [paid random item restrictions](https://create.roblox.com/docs/production/monetization/paid-random-items). |
| Steam | [Pricing and supported models](https://partner.steamgames.com/doc/store/pricing), [in-game purchases](https://partner.steamgames.com/doc/features/microtransactions). |
| Apple App Store | [Current App Review Guidelines, section 3](https://developer.apple.com/app-store/review/guidelines/). |
| Google Play | [Current developer program policies](https://support.google.com/googleplay/android-developer/answer/18977446). |

If the user requests paid randomized drops, first establish whether the audience and platform make them suitable and suggest guaranteed direct purchase alternatives. Apple, Google Play and Roblox have explicit restrictions or odds disclosure requirements. Verify requirements by region and audience instead of treating disclosure as sufficient for all situations. For Roblox, even indirectly paid randomness can be restricted per player. Test the player's allowed routes before launch. The relevant official policies are linked in the table above.

### Plan revenue without guessing

Estimate costs, ongoing support and the value of the offer. Use explicit assumptions, units and scenarios. Reconcile with actual platform financial reports before reporting earnings. Distinguish gross revenue from net receipts, platform fees, taxes, refunds, acquisition expense and production costs. Check the lowest and expected scenarios as well as the optimistic case.

Illustrative monthly planning scenario, in US dollars (inputs invented solely to explain the math):

| Input or metric | Calculation | Value |
|---|---|---:|
| Monthly active players (MAU) | Unique active players in month | 10,000 |
| Paying players | 2% × 10,000 | 200 |
| Average gross revenue per payer | Assumed monthly spend | $10 |
| Gross in-app purchase revenue | 200 × $10 | $2,000 |
| Net receipts after hypothetical fees and refunds | $2,000 − $600 − $80 | $1,320 |
| Illustrative operating expenses | Assumed expenses | $900 |
| Illustrative remainder before other taxes/costs | $1,320 − $900 | $420 |

The scenario demonstrates illustrative calculations using hypothetical fees. For a premium game, substitute units/demos, paid copies and net realized price. For a subscription, include renewal and cancellation. Useful planning variables are acquisition cost, active users, payer conversion, repeat purchases, gross/net receipts and hosting/support costs. Test the purchasing path alongside the playable design, without making real financial changes as part of a prototype.

## Playtest, player research and evidence

Measure whether the intended experience has been delivered. Automated systems tests, performance profiling, static simulations and human play observation answer different questions. Validate the appeal of new mechanics, art, monetization and UI with representative players. A technical smoke test confirms aspects of functionality, while audience research provides direct evidence of enjoyment.

### Practical design test workflow

1. Write the desired experience and current issue, with a specific falsifiable hypothesis (e.g. "Players miss the route sign because its symbol blends into background art"). Inspect actual gameplay and find what behavior creates the issue.
2. Establish baseline clips, screenshots, metrics and scenarios. Choose the smallest playable slice containing the main activity. If the project is early, a greybox (simple prototype map) is enough to observe mechanics before expensive production work.
3. Implement a coherent candidate and exercise its real entry points. Cover success, miss, failure, recovery and different input/device modes. If relevant, use adaptive graphics, accessible settings and multiplayer cases.
4. Recruit representative consenting players, including fresh eyes, rather than relying solely on the creator's familiarity. Let them play with minimal coaching. Record observable struggles, timing and outcome. Ask neutral questions such as "What were you trying to do?", "What did you expect to happen?" and "Which part would you choose to play again?".
5. Separate usability issues (could the player act as intended?), appeal (did they enjoy it?), difficulty (what challenge did they perceive?), quality (did it run reliably?), and economic fairness. Prioritize severe repeatable issues that block or misdirect players.
6. Iterate. A small playtest can uncover useful problems but cannot estimate a population-wide effect with confidence. If the live game has appropriate traffic and instrumentation, test a clear hypothesis in an authorized experiment, define the metrics and stop conditions before it starts, compare similar cohorts, and use human observations to interpret results. [Games User Research methods](https://gamesuserresearch.com/games-user-research-methods/) · [Usability playtests](https://gamesuserresearch.com/find-usability-issues-in-games-with-playtests/) · [Roblox experiments](https://create.roblox.com/docs/production/experiments).

### Metrics explained

Select metrics that capture the player experience and project stage. Do not add analytics or tracking by default for a simple offline prototype. For a connected product, use its existing data model or an authorized platform analytics service and collect only appropriate events and consented data. [Roblox analytics](https://create.roblox.com/docs/production/analytics) and [Unity analytics measures](https://docs.unity.com/en-us/analytics/data-explorer/data-explorer-v2) illustrate common reporting definitions.

| Metric | How to read or calculate it | Important interpretation |
|---|---|---|
| First meaningful action | Time and completion rate for arriving at representative enjoyable play | Listen for confusion and whether players know why the action matters. |
| FTUE funnel conversion | Unique eligible players completing each ordered step divided by those starting the funnel. Also inspect adjacent-step conversion | A drop-off may be a bug, confusing goal, technical issue, content mismatch or reasonable choice. |
| Retention D1 / D7 / D30 | Share of a new-player cohort active on day 1, 7 or 30 according to the host's day definition | Relevant to continued play. Finite games can be successful through completion and satisfaction. |
| Session duration | Typical and distribution of active play durations | Account for inactivity and interruptions. Short sessions may suit the genre. |
| Completion / retry rates | Successful completions and retry counts for a defined challenge | Helps locate barriers. Pair with player feedback about fairness and difficulty. |
| DAU / MAU | Unique daily / monthly active users | Define active user, date boundaries and inclusion of offline play. Avoid counting sessions as people. |
| Conversion rate | Paying unique players divided by eligible active players in the same period | Measure informed choices, refunds, accessibility and experience of non-payers too. |
| ARPU / ARPDAU | Revenue per active player in a named period / per daily active player | Specify gross or net, date range and revenue types included. |
| ARPPU | Revenue divided by unique paying players during the same period | Track concentration of spending and avoid targeting vulnerabilities. |
| LTV / CAC | Expected net value of a customer over their lifetime / cost of acquiring a customer. Label measure and model | Estimate uncertainty, repayment horizon, costs and cohort comparability. Early projections can be unstable. |
| Refunds, cancellations, purchase failures | Counts/rates for the in-game store and relevant denominators | Investigate poor clarity, unexpected transactions, missing entitlements and reliability. |
| Enjoyment, fairness, willingness to return | Player response to neutral questions and behavioral evidence in representative playtests | Subjective, audience-specific evidence. Gather direct feedback even if numerical metrics are available. |

Example funnel (fictional counts): of 100 new players, 85 spawn successfully, 70 find the first task, 60 complete it, and 55 perform the next loop. Overall first-task completion is 60/100 = 60%. The find-task-to-complete conversion is 60/70 ≈ 86%. Use additional observations to explain departures. Inspect clips, performance errors, survey/interview results, and group sizes before choosing the fix.

```mermaid
flowchart TD
    A[100 enter] --> B[85 spawn]
    B --> C[70 find first task]
    C --> D[60 finish]
    D --> E[55 repeat]
```

### Choose the right measures for the game

- Finite story, visual novel and short horror: comprehension, emotional response, pacing, accessibility and completion. Consider replay or long-run daily return only if the design intends it.
- Puzzle or platformer: learnability, attempt distribution, retry downtime, solve strategies, player-reported fairness and progression through challenges.
- Competitive game: match completion, time to meaningful play, latency, perceived fairness, role balance, skill distribution and player safety. Examine match quality and satisfaction for different skill levels.
- Simulation, open world and crafting: successful player journeys, discovery, creative expression, resource economy, performance during realistic sessions, and optional sustained play.
- Live-service or social game: alongside enjoyment, examine cohort retention, content uptake, meaningful social interactions, technical reliability, safety, and store transparency/refund guardrails.

Metrics change according to genre, audience, platform, acquisition channels, season, version, device and measurement definitions. Compare the project to its own baseline and appropriately comparable experiences. Avoid claiming a universal target for fun or retention. For any change intended to improve retention or monetization, track the corresponding experience and fairness outcomes alongside duration and spending. [Roblox retention guidance](https://create.roblox.com/docs/production/analytics/retention).

## Produce a usable design brief and implementation plan

When the user asks for a game or an important design overhaul, prepare these details at the point where they help implementation. For smaller changes, use the relevant items only. Give a plain-language explanation of the proposed experience and where the user can see it.

- [ ] Player fantasy, audience and two or three specific design pillars supported by the project.
- [ ] Representative playable loop: player actions, decisions, feedback, outcomes and the next goal.
- [ ] First session, learning and onboarding, difficulty assists, accessibility, input modes and safe stopping/resuming.
- [ ] Core mechanics, progression, atmosphere and UI feedback. Use the matching engine, art and HUD references to turn this into implementation details.
- [ ] Scoped vertical slice or candidate change, with actual source files/components and engine entry points identified.
- [ ] Economy and optional revenue model, if appropriate, with transparent pricing, fair free path, authorized test environment and platform-specific rules.
- [ ] Player journey acceptance checks, relevant physical-device or playable runtime checks, performance and failure/recovery cases.
- [ ] Evidence from real play, any measurement assumptions, open hypotheses and the useful next iteration.

Example response for a vague brief: "You want the player to feel like a capable underground mechanic. I'll make the first mission about finding and fixing an air pump: players learn one clear action, see a satisfying mechanical response, then choose a route to explore. That gives the world a purpose from the first minute. I'll exercise those choices in the engine and check that the HUD communicates the actual machine state. If you also want revenue, I'd start with optional workshop and airship cosmetics once the free experience is satisfying."

## References for deeper research

- Hunicke, LeBlanc and Zubek. *MDA: A Formal Approach to Game Design and Game Research* (2004). [AAAI](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).
- Ryan, Rigby and Przybylski. *The Motivational Pull of Video Games: A Self-Determination Theory Approach* (2006). [Original paper](https://selfdeterminationtheory.org/SDT/documents/2006_RyanRigbyPrzybylski_MandE.pdf).
- Sweetser and Wyeth. *GameFlow: A Model for Evaluating Player Enjoyment in Games* (2005). [DOI](https://doi.org/10.1145/1077246.1077253).
- Swink. *Game Feel: A Game Designer's Guide to Virtual Sensation* (2009). [Publisher](https://www.routledge.com/Game-Feel/Swink/p/book/9780123743282).
- Bromley. *Five Essential Playtests Throughout Development* (2024). [Games User Research](https://gamesuserresearch.com/five-essential-playtests-throughout-development/).
- Xbox Accessibility Guidelines. [Microsoft Game Dev](https://learn.microsoft.com/gaming/accessibility/guidelines).
- Roblox Creator Hub. [Design core loops](https://create.roblox.com/docs/production/game-design/core-loops), [onboarding](https://create.roblox.com/docs/production/game-design/onboarding) and [retention](https://create.roblox.com/docs/production/analytics/retention).
- Consumer purchase protections. [US FTC enforcement example](https://www.ftc.gov/enforcement/refunds/fortnite-refunds) · [EU CPC Network virtual currency principles, 2025](https://commission.europa.eu/document/download/8af13e88-6540-436c-b137-9853e7fe866a_en?filename=Key+principles+on+in-game+virtual+currencies.pdf).

The framework descriptions summarize published research. The example game, scenarios, diagrams, prices, curves and sample calculations are original illustrative design material. Validate decisions against actual audience, engine, product state, current platform policies and measured behavior.
