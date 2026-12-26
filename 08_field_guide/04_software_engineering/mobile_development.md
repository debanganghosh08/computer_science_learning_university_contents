# Mobile development

> Building apps for phones, where the system can stop you at any moment, the network comes and goes, and a release cannot be taken back quickly.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [React and component architecture](react_and_ui_architecture.md), [API design](api_design.md) | [MOB301](../../03_majors/mobile_engineering/year_3/MOB301_android_with_kotlin_and_jetpack_compose/README.md), [MOB302](../../03_majors/mobile_engineering/year_3/MOB302_ios_with_swift_and_swiftui/README.md), [MOB303](../../03_majors/mobile_engineering/year_3/MOB303_cross_platform_apps_flutter_and_react_native/README.md), [MOB304](../../03_majors/mobile_engineering/year_3/MOB304_mobile_architecture_offline_first_and_sync/README.md) |

## What it is and why it exists

A student fills in a long form on a phone. A call comes in. When they return, the form is empty. Nothing crashed. The system simply needed memory and ended the app while it was out of sight.

Mobile development differs from web and server work in four ways:

- **The system is in charge.** It pauses, resumes and ends your app as it likes.
- **Resources are small.** Battery, memory and data cost the user something.
- **The network is unreliable.** Lifts, trains and weak signal are normal.
- **Old versions live on.** You ship through a store, and many users update late or never.

There are two main platforms. **Android** apps are usually written in **Kotlin**. Apple's **iOS** apps are written in **Swift**. Cross-platform tools let one team target both.

## How it works

### The life cycle

An Android **activity** (a container for your screens) moves through states, and the system calls your code at each change.

```mermaid
stateDiagram-v2
    [*] --> Created: onCreate
    Created --> Started: onStart
    Started --> Resumed: onResume
    Resumed --> Paused: onPause
    Paused --> Resumed: onResume
    Paused --> Stopped: onStop
    Stopped --> Started: onRestart, then onStart
    Stopped --> Destroyed: onDestroy
    Destroyed --> [*]
```

Two events surprise beginners. A **configuration change**, such as rotating the phone, destroys and recreates the activity by default. **Process death** happens when the system reclaims memory from an app in the background, and it may not call `onDestroy` first. So save what matters before you leave the screen.

SwiftUI exposes a smaller picture called the **scene phase**: active, inactive and background.

### Declarative UI

Both platforms now describe screens as functions of state, the same idea as React. On Android this is **Jetpack Compose**, on Apple platforms **SwiftUI**. These samples need Android Studio or Xcode.

```text
// Kotlin, Jetpack Compose
@Composable
fun Counter() {
    var count by rememberSaveable { mutableStateOf(0) }   // survives rotation and process death
    Button(onClick = { count++ }) { Text("Tapped $count times") }
}
```

```text
// Swift, SwiftUI
struct Counter: View {
    @State private var count = 0
    var body: some View {
        Button("Tapped \(count) times") { count += 1 }
    }
}
```

### Architecture

Google's guide recommends at least two layers, and the same shape works on iOS.

```mermaid
flowchart TD
    UI["UI layer: screens render state"] -->|"events"| VM["State holder, such as a ViewModel"]
    VM -->|"state"| UI
    VM --> R["Repository: the single source of truth"]
    R --> DB["Local database"]
    R --> API["Network API"]
```

State flows down and events flow up, which the guide calls **unidirectional data flow**. Do not keep data in activities: they are destroyed and recreated.

### Offline-first

An **offline-first** app keeps working without a network. The screen reads from the local database, never straight from the server. A background sync keeps the two in step.

Writes need a choice. Some must happen online, such as a money transfer. Others can be saved locally, queued in an **outbox** and sent later. When two devices change the same item, you need a rule. "Last write wins" is simple and silently discards one change. Merging field by field, or data types designed to merge (**CRDTs**), keep more and cost more.

## Worked example

**An outbox that survives a bad network.** The dangerous case is not "offline". It is "the server got it, but the reply never arrived".

```python
class Server:
    def __init__(self):
        self.notes, self.seen = [], set()

    def add(self, op_id, text):
        if op_id not in self.seen:                     # the same operation twice does nothing
            self.seen.add(op_id)
            self.notes.append(text)

class Phone:
    def __init__(self, server):
        self.server, self.online = server, False
        self.screen, self.outbox, self.next_id = [], [], 1

    def add_note(self, text):
        op = (f"phone1-{self.next_id}", text)
        self.next_id += 1
        self.screen.append(text)                       # 1. show it at once, from local data
        self.outbox.append(op)                         # 2. remember to send it
        self.sync()

    def sync(self, lose_reply=False):
        while self.online and self.outbox:
            self.server.add(*self.outbox[0])
            if lose_reply:                             # sent, but the signal dropped before "OK"
                print("  reply lost, keeping the operation")
                return
            self.outbox.pop(0)                         # remove only after the server confirms

server = Server()
phone = Phone(server)
phone.add_note("buy rice")
phone.add_note("call Amma")
print(f"offline: screen={phone.screen} waiting={len(phone.outbox)} server={server.notes}")

phone.online = True
phone.sync(lose_reply=True)
print(f"after a bad sync: waiting={len(phone.outbox)} server={server.notes}")

phone.sync()
print(f"after a good sync: waiting={len(phone.outbox)} server={server.notes}")
```

Output:

```text
offline: screen=['buy rice', 'call Amma'] waiting=2 server=[]
  reply lost, keeping the operation
after a bad sync: waiting=2 server=['buy rice']
after a good sync: waiting=0 server=['buy rice', 'call Amma']
```

The note "buy rice" was sent twice and stored once, because each operation carries an id. In a real app the outbox is a database table, so it survives process death, and a system scheduler such as Android's WorkManager drains it.

## Where it is used

- **Consumer apps:** payments, shopping, chat, travel.
- **Field work:** delivery, surveys, health workers and farm advisers who often have no signal.
- **Companion apps** for cars, watches and home devices.
- **Internal tools** that need the camera, location or notifications.

## Choices and trade-offs

| Approach | How it draws | Good when | Costs you |
|---|---|---|---|
| **Native** (Compose, SwiftUI) | The platform's own toolkit | Best platform fit, newest features first | Two codebases, two skill sets |
| **Flutter** (Dart) | Draws its own widgets | One codebase with the same look everywhere | Platform controls are recreated, not borrowed |
| **React Native** (JavaScript or TypeScript) | Drives real native views | Teams that know React | A layer between you and the platform |
| **Web app** | The browser | Content and forms, no store needed | Limited device access, weaker on some platforms |

In December 2026 the latest stable releases listed were Flutter 3.50 and React Native 0.89. React Native's "New Architecture", which lets JavaScript call native code directly, has been the default for new projects since 0.76.

### Store release

Both stores review apps and set rules that change every year. Check the current ones before you plan a date.

| | Google Play | Apple App Store |
|---|---|---|
| Developer fee | US$25, once | US$99 per year, with waivers for some organisations |
| Current build rule | Since 31 August 2026, new apps and updates must target Android 16 (API 36); Wear OS, TV, car and XR apps have lower levels | Since 28 April 2026, uploads must be built with Xcode 26 and SDK 26 or later |
| Extra step | New personal accounts need a closed test with at least 12 testers for 14 days before production | App Review of each submission |

Android also began requiring **developer verification** on 30 September 2026 in Brazil, Indonesia, Singapore and Thailand, with a global rollout announced for 2027. This first stage covers apps installed from participating stores on certified devices. Developers who distribute only outside Play have to verify too, through a separate console.

## Common mistakes

1. **Keeping state only in memory.** Test by rotating the phone and by letting the system end your background app.
2. **Doing slow work on the main thread.** The screen freezes and the system may report the app as not responding.
3. **Treating the server as the source of truth for the screen.** Every tunnel then shows a spinner.
4. **Asking for all permissions at first launch.** Ask when the feature is used, and cope with "no".
5. **Breaking old clients.** Removing an API field crashes apps you can no longer change.
6. **Secrets inside the app.** Anyone can unpack an app. Keep private keys on your server.

## What strong engineers know

- **Your API has many live versions.** Change it only in additive ways, and build a "please update" path before you need it.
- **A release cannot be recalled.** Use staged rollouts, crash reporting and server-side feature flags, so that a bad feature can be switched off without a new build.
- **Sync is a distributed systems problem.** Ids for each operation, idempotent writes and a stated conflict rule prevent the bugs that only appear on bad networks.
- **Test on a cheap phone.** Start-up time, memory and jank that are invisible on a flagship are obvious on an entry-level device.
- **Learn one platform deeply first.** Life cycle, navigation, storage and permissions carry across. Cross-platform work still needs native knowledge when something breaks.

## Practice

1. **Survive rotation (1 hour).** Build a counter and a text field in Compose or SwiftUI. *Done when* both keep their values after rotation and after the app is killed in the background (SwiftUI needs stored state for that).
2. **Extend the outbox (1 hour).** Add "delete note" and make two phones edit offline. *Done when* you have written your conflict rule and a test shows it.
3. **Offline list (3 hours).** Show data from a public API out of a local database, with a refresh. *Done when* it opens instantly in flight mode with the last data.

## Check yourself

<details><summary>1. A form loses its contents when the phone is rotated. Why?</summary>

The activity was destroyed and recreated, and the values lived only in the old instance. Keep them in saveable state or a state holder.
</details>

<details><summary>2. Why should the screen read from the local database even when online?</summary>

There is then one source of truth and one code path. The network updates the database and the screen follows, online or not.
</details>

<details><summary>3. The same order was created twice after a weak connection. What was missing?</summary>

An operation id that the server remembers, so that a retry is recognised. The client should also remove an item from its queue only after confirmation.
</details>

<details><summary>4. When would you choose native over cross-platform?</summary>

When the app depends heavily on platform features, such as camera pipelines, widgets or background work, or must follow each platform's look closely.
</details>

<details><summary>5. Why keep old API behaviour working?</summary>

Users update late or never. You cannot force the old code off their phones, only refuse to serve it, which should be a planned step.
</details>

## Watch and read

- [CRDTs for Mortals](https://www.youtube.com/watch?v=DEcwa68f-jY), James Long, dotJS 2019. Sync without conflicts, explained simply.
- [CRDTs: The Hard Parts](https://www.youtube.com/watch?v=x7drE24geUw), Martin Kleppmann. What simple merging gets wrong.
- [Android: Guide to app architecture](https://developer.android.com/topic/architecture). The layers and principles.
- [Android: Build an offline-first app](https://developer.android.com/topic/architecture/data-layer/offline-first). Read and write strategies.

## Sources

Checked December 2026.

- [Android: Guide to app architecture](https://developer.android.com/topic/architecture)
- [Android: Activity life cycle](https://developer.android.com/guide/components/activities/activity-lifecycle)
- [Android: Offline-first apps](https://developer.android.com/topic/architecture/data-layer/offline-first)
- [Android: Target API level requirements](https://developer.android.com/google/play/requirements/target-sdk)
- [Android developer verification](https://developer.android.com/developer-verification)
- [Play Console Help: testing requirements for new personal accounts](https://support.google.com/googleplay/android-developer/answer/14151465)
- [Play Console Help: get started, registration fee](https://support.google.com/googleplay/android-developer/answer/6112435)
- [Apple: Upcoming requirements](https://developer.apple.com/news/upcoming-requirements/)
- [Apple: Developer Program, what's included](https://developer.apple.com/programs/whats-included/)
- [Apple: ScenePhase](https://developer.apple.com/documentation/swiftui/scenephase)
- [Flutter release notes](https://docs.flutter.dev/release/release-notes) and [architectural overview](https://docs.flutter.dev/resources/architectural-overview)
- [React Native versions](https://reactnative.dev/versions) and [New Architecture](https://reactnative.dev/architecture/landing-page)

_Last reviewed: 2026-12_
