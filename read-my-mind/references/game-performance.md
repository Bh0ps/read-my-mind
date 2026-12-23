# Optimize a game without losing what players like

“It feels slow” can mean a low frame rate, one long frame, late input, rubber-banding, slow loading, an editor blocked by another job or a game loop that simply takes too long. Identify the device, build, scene and player action. Preserve intended art direction, simulation, access settings, progression and multiplayer fairness.

[![Two views of a festival bridge. Fewer overlapping sparks and clouds give the player a clearer sightline.](../assets/field-notes/festival.jpg)](../assets/field-notes/festival.jpg)

These original art studies illustrate a visibility trade-off. **A screenshot cannot prove a frame-time improvement.** Check actual GPU cost and player recognition on the same route before keeping a change.

## Work in this order

1. **Reproduce.** Identify the platform, device, target frame rate, display mode, resolution, quality tier, player count and camera. Repeat the same save, route, weather and input. If there is no target, state an assumption and measure the baseline. Avoid promising a universal frame rate.
2. **Capture.** Profile a representative play segment, including the heavy moment and recovery. Compare a cold first visit and a repeat. Capture actual frame times and a trace around a slow frame. Separate editor, development and release-like runs. Record frame caps, VSync, upscaling, background load and profiler overhead.
3. **Isolate.** Choose the most likely limiting stage from evidence. Change one variable in a temporary comparison. Record the predicted effect. An unchanged result is evidence to reconsider the cause. CPU and GPU stages can overlap. Adding their durations can overstate frame time. Waiting for present, a cap or another thread can disguise the bottleneck.
4. **Change.** Fix the measured cost in the owning system. Preserve rules, visual priorities and input behavior. Restore temporary switches. Leave unrelated workloads and system settings alone.
5. **Compare.** Repeat the same route on the intended hardware, with similar thermal and power conditions. Inspect the worst frames and the ordinary ones. Check memory, input, appearance, a second scene and a lower tier if relevant. Retain the accepted version and report the trade-off.

## Pick the first experiment

| What the player sees | What to measure or separate | Try this if the trace agrees | Protect |
|---|---|---|---|
| Looking across town slows everything | GPU time and draw submission. Briefly lower internal render resolution at a fixed camera. A gain suggests pixel-related work. No gain leaves several possible causes. | Inspect expensive passes, light overlap, screen effects and transparency. Test visibility, distance tiers and batching for repeated geometry. | Silhouette, distant objectives, text clarity, navigation and shadow cues. |
| Frame time grows with enemies | Game or main thread, animation, physics, scripts and pathfinding at increasing entity counts | Reduce redundant per-frame searches. Share queries, use events or spatial partitioning. Stagger nonurgent distant updates. | Hit timing, collision, targeting, authoritative outcomes and behavior when a target comes near. |
| First explosion freezes, repeats are fine | Capture the first trigger and compare a second trigger. Look for loading, shader or pipeline creation, decompression or allocations. | Prepare likely effects during an appropriate load step. Stage streaming and warmup. Keep a bound on memory. | First use, startup time, memory pressure and less common effects. |
| A hitch repeats every few seconds | Compare long frames with garbage collection, serialization, autosave, logging and periodic jobs | Reuse expensive short-lived buffers where justified. Spread work or reduce needless allocation. Bound pools and clear stale references. | Saves, data integrity, retained memory and new-session cleanup. |
| It starts smooth and gets worse | Track memory before, during and after repeated joins, scene changes or rounds. Compare device temperature and clock behavior. | Release subscriptions and unused resources. Test sustained load and adaptive quality on the actual device. | Avoid classifying a stable cache as a leak. Verify memory recovers and quality avoids rapid oscillation. |
| Other players jump while the camera stays smooth | Compare local frame times, round-trip delay, jitter, packet loss, replication rate, server step time and corrections. | Inspect one problematic action on client and server. Send relevant changes, reduce redundant updates and review prediction and reconciliation. | Server authority, fairness and behavior with late or repeated messages. Retest two clients, rejoin and a degraded link in a test environment. |
| It feels heavy even at the target rate | Input sample, queue, simulation tick, camera damping, animation anticipation, presentation timing and display | Compare raw input and response timing with smoothing adjusted in a temporary build. Check different refresh rates and controller or touch input. | Keep accessibility options, intentional inertia and frame-rate-independent motion. A frame counter cannot establish input-to-display latency. |
| Menus or many nameplates cost more than the scene | UI layout, text shaping, redraws, object count and transparent overlap | Update values on change. Reuse rows and isolate rapidly changing widgets. Skip work on truly hidden panels. | Focus, captions, localization, readable text, pause, split screen and selection. |
| Loading is slow or the scene pops in | Time to first control, asset I/O, network, decompression, shader preparation, memory and first interaction | Prioritize the immediate path. Load adjacent content ahead of use. Keep a usable waiting and retry state. | Collision and spawn safety, predictable memory and recoverability on interruption. |
| A finished build is fine but the editor is slow | Compare play in editor with a standalone build. Observe imports, compilation, concurrent builds and profiling. | Isolate heavy development jobs when allowed. Close only your own disposable tests. | The user's active work and system settings. Never attribute all lag to the game or other agents without evidence. |

## Frame time in ordinary language

In the optional [offline production lab](https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html), change a single frame and the target to see which numbers move.

A target of `F` frames per second gives approximately `1000 / F` milliseconds per frame. Check actual presentation timing, the distribution, the worst events and how often the budget is missed.

| Target FPS | Time per frame |
|---:|---:|
| 30 | 33.33 ms |
| 60 | 16.67 ms |
| 90 | 11.11 ms |
| 120 | 8.33 ms |
| 144 | 6.94 ms |

**Worked example.** Suppose 99 frames take 14 ms each and one takes 80 ms. The throughput is 100 frames in 1.466 seconds, about 68 FPS. At a 60 FPS target, one frame still misses badly. With nearest-rank percentiles even p99 is 14 ms here. Report the 80 ms maximum and the event that caused it. Quantiles depend on sample length and method. Avoid turning a reciprocal percentile into a claimed “1% low” without defining the measurement. Repeat a long enough route to sample the real problem.

## Where to look

Verify the project version, build options and target hardware before using these routes.

- **Unreal Engine.** Follow the [profiling introduction](https://dev.epicgames.com/documentation/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine). In an appropriate development build use [`stat unit` and related counters](https://dev.epicgames.com/documentation/unreal-engine/stat-commands-in-unreal-engine) to compare frame, game, draw and GPU time. Inspect the slow interval in [Unreal Insights](https://dev.epicgames.com/documentation/unreal-engine/unreal-insights-in-unreal-engine). Compare screen percentage or [dynamic resolution](https://dev.epicgames.com/documentation/unreal-engine/dynamic-resolution-in-unreal-engine) cautiously. Use [network profiling](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-network-profiler-in-unreal-engine) for replication and the [engine guide](unreal-engine.md) for UMG, lighting and build checks. Keep profiling overlays out of player builds.
- **Roblox.** Separate client, server and network with [performance statistics](https://create.roblox.com/docs/performance-optimization/identify). Use the [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler) and [tag reference](https://create.roblox.com/docs/performance-optimization/microprofiler/tag-table). Review [common bottlenecks](https://create.roblox.com/docs/performance-optimization/improve) and [design constraints](https://create.roblox.com/docs/performance-optimization/design). Test missing or delayed objects when using [streaming](https://create.roblox.com/docs/workspace/streaming). Verify on [representative hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) and multiple clients where relevant.
- **Unity.** Use the [Profiler](https://docs.unity3d.com/6000.0/Documentation/Manual/Profiler.html) with a connected [target player](https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-profiling-applications.html). Start with CPU Timeline, Rendering, Memory, UI and GPU modules where supported. Inspect allocations and draw calls. Check whether deep instrumentation changed the timing. Compare a representative player build.
- **Godot.** Use [the profiler](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html) and separate [CPU work](https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html) from [GPU work](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html). Compare script, physics and frame time with the target renderer. Watch overdraw and expensive repeated work. Confirm exported behavior.
- **Browser.** Record the real interaction with [DevTools Performance](https://developer.chrome.com/docs/devtools/performance). Inspect long main-thread tasks, rendering, layout, paint, input and raster work using the [browser rendering guide](https://web.dev/articles/rendering-performance). Check device pixel ratio, canvas size and WebGL resources. Verify normal foreground playback on the target browser.
- **Mobile.** Test an actual sustained session on appropriate devices. Check [Android presentation pacing](https://developer.android.com/games/sdk/frame-pacing) and [thermal feedback](https://developer.android.com/games/optimize/adpf/thermal) or [Apple Metal performance analysis](https://developer.apple.com/documentation/xcode/analyzing-the-performance-of-your-metal-app). Keep power, accessibility, animation and touch response in scope.

## Example report

Use the project's existing tracker. Record the build and target, repeatable route and duration, actual pre-change measurements, evidence of the limiting stage, change, post-change measurements, visual and gameplay checks, remaining limitations and how to undo the change. Label simulated data. Keep raw captures private if they contain user data.

If the runtime is unavailable, inspect the code or assets and state the hypothesis. Give the shortest actionable capture procedure. Limit claims to what was observed. Do not mark an FPS goal achieved because the game compiled.
