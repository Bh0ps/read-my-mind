# One brief, two designs

[Open the offline design clinic](../assets/design-clinic.html) to switch examples, zoom in or run the watering demonstration. Use these comparisons to diagnose a specific problem. A familiar style can work beautifully when it supports the task. These are authored comparisons using fictional products, places, messages and data. They are illustrative, independent of any generator or customer.

Read one example matching the brief. If an example conflicts with the user's requirements or access needs, follow the current project. For a wider review, use [the diagnostic guide](design-review.md), [audience checks](people-and-context.md) or [sources](evidence-library.md).

## Garden game · Show when to stop watering

> I want the game to feel polished when I water the plants.

| First draft | Revised example |
|---|---|
| [![A gardener is mid-pour behind six panels. Velocity reads 0 m/s. Nothing identifies how long to water.](../assets/design-clinic/generic-garden.jpg)](../assets/design-clinic/generic-garden.jpg) | [![A gardener waters a seedling. A droplet, the word Watering and a partial fill sit beside the active bed.](../assets/game-huds/style-cozy-clay.jpg)](../assets/game-huds/style-cozy-clay.jpg) |
| The overlay knows the player’s coordinates but leaves the player guessing when to release. | The nearby fill answers the timing question. If watering is instant, let the wet soil confirm it and skip the meter. |

**Check the result** — Cancel at halfway and move to another bed. The next plant must reflect its own state.

## Rally game · Keep speed when it matters

> Make it easier to judge when to slow down.

| First draft | Revised example |
|---|---|
| [![The dashboard shows 23.89 m/s, coordinates, a crosshair and five irrelevant slots as the car approaches a left bend.](../assets/design-clinic/generic-rally.jpg)](../assets/design-clinic/generic-rally.jpg) | [![A large 86 km/h readout and gear 3 sit clear of the car. A left 3 pace note gives 60 m to the turn.](../assets/game-huds/style-motorsport.jpg)](../assets/game-huds/style-motorsport.jpg) |
| A raw measurement can be correct and still hard to use at a glance. The repeated panels distract from the road. | Convert the same speed to the preferred unit, keep the current gear and put the next bend where a quick glance is enough. Here, 23.89 m/s rounds to 86 km/h. |

**Check the result** — Check braking, reverse and a unit change. The road and the next pace note should remain visible.

## Birdwatching · Leave the view clear

> I want to slow down and notice the birds.

| First draft | Revised example |
|---|---|
| [![A floating objective, a reticle, energy, coins, a bar of icons, progress and velocity frame a still egret.](../assets/design-clinic/generic-field.jpg)](../assets/design-clinic/generic-field.jpg) | [![An egret and its reflection stand unobstructed in a watercolor landscape with a distant lighthouse.](../assets/game-huds/style-field-observation.jpg)](../assets/game-huds/style-field-observation.jpg) |
| The interface suggests a race to earn something. There is no timer, stamina system or currency in the brief. | Let the silhouette be the subject. Make help and identification tools available on demand. Preserve any captions and guidance the player enabled. |

**Check the result** — Check whether a newcomer can discover the field guide and get back to the same bird. Repeat with assistance on.

## Local services · Name the repair and the area

> Make our joinery site feel trustworthy. People keep asking if we fix sash windows.

| First draft | Revised example |
|---|---|
| [![Alder Joinery promises excellence and offers vague Get started and Learn more buttons. No area or repair is named.](../assets/design-clinic/before-trades.jpg)](../assets/design-clinic/before-trades.jpg) | [![A timber sash and brass fastener sit beside Timber sash window repairs, Bristol and Bath, symptoms and a repair enquiry.](../assets/design-clinic/after-trades.jpg)](../assets/design-clinic/after-trades.jpg) |
| Polished slogans make someone with a stuck sash hunt for the basics. Recoloring the page leaves that gap intact. | Lead with the service, region and recognizable faults. Include a relevant image and explain what helps the team respond. In production, verify the work, rights and locations. |

**Check the result** — On a narrow phone, find the repair and service area. Send a test enquiry, recover from an error and confirm its destination.

## Shop · Make the product easy to judge

> People keep asking how big the cup is and what it costs delivered.

| First draft | Revised example |
|---|---|
| [![A small blue cup sits next to a generic slogan, crossed-out price, countdown, low-stock claim and fabricated reviews.](../assets/design-clinic/before-store.jpg)](../assets/design-clinic/before-store.jpg) | [![A close-up of the same cup shows its handle. The page lists 90 ml, stoneware, £24, £3 UK delivery and a £27 total.](../assets/design-clinic/after-store.jpg)](../assets/design-clinic/after-store.jpg) |
| A made-up discount and urgency push a purchase while concealing the size. Unsupported social proof must go. | Let the actual item lead. Show capacity, material, variation and total for the stated destination. Use the store’s real source for price and availability. |

**Check the result** — Change quantity or region and verify the recomputed total. Test unavailable stock. Use a test checkout only.

## Dispatch · Put exceptions before averages

> Tell my dispatchers which jobs need attention first.

| First draft | Revised example |
|---|---|
| [![Four rising metrics and a smooth line chart provide no actionable job list or trustworthy baseline.](../assets/design-clinic/before-ops.jpg)](../assets/design-clinic/before-ops.jpg) | [![A dispatch table at 10:00 lists two late jobs, 40 and 15 minutes overdue, and a third with a missing time. Each row has an action.](../assets/design-clinic/after-ops.jpg)](../assets/design-clinic/after-ops.jpg) |
| The summary cannot identify the first call. Its trend has no useful unit or reference period. | Preserve density for comparison. Order overdue work, mark missing values explicitly, show data freshness and tie every action to a specific job. |

**Check the result** — Advance the clock, delay the sync and correct a missing time. Check ordering, source totals and a failed assignment.

## Spanish form · Explain the exact repair

> La gente no entiende qué falla al entrar con su carné.

| First draft | Revised example |
|---|---|
| [![An English sign-in card removes the labels after typing. A generic message says something went wrong.](../assets/design-clinic/before-form.jpg)](../assets/design-clinic/before-form.jpg) | [![Spanish labels remain visible. Card number 073254 is retained with a message that six of the required eight digits were entered.](../assets/design-clinic/after-form.jpg)](../assets/design-clinic/after-form.jpg) |
| The message changes language and gives no field, rule or way to correct it. | Keep the reader’s language, the leading zero and the valid entry. Explain the missing digits and where to find them. A format check must not disclose account status. |

**Check the result** — Test six, eight and non-digit input, keyboard order, screen-reader announcement, zoom and retry. Preserve non-sensitive entries only.

## Visitor email · Put the change in the subject

> Make this museum notice clearer for ticket holders.

| First draft | Revised example |
|---|---|
| [![The notice announces an access adjustment and asks readers to plan accordingly without giving the date or entrance.](../assets/design-clinic/before-writing.jpg)](../assets/design-clinic/before-writing.jpg) | [![The subject names the west entrance and 18 May. The notice confirms ticket validity, explains the step-free route and offers help.](../assets/design-clinic/after-writing.jpg)](../assets/design-clinic/after-writing.jpg) |
| Formal reassurance has displaced the facts a visitor needs before leaving home. | Name the entrance and date, state whether tickets change, give the route and include a working help channel. Confirm these facts with the venue first. |

**Check the result** — Read only the subject and opening. Then ask someone to describe the route, timing and help option without guessing.
