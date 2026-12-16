# RxJS and reactive programming

[Phase 6 course](../Courses-To-Take-First.md) · [Reading](https://rxjs.dev/guide/overview) · [Project](../Hands-On/README.md)

## W23 · Stream basics

An observable describes delivery over time. A subscription owns a particular execution or attachment.

**Practice** — Observe two subscriptions to a cold request then compare a shared event source. Subscribe late to each subject type.

**Ready when** — Predict request count, replay and completion for late observers.

- [ ] P06.01 What RxJS is
- [ ] P06.02 Why Angular uses RxJS
- [ ] P06.03 Reactive programming
- [ ] P06.04 Observable
- [ ] P06.05 Observer
- [ ] P06.06 Subscription
- [ ] P06.07 Observable vs Promise
- [ ] P06.08 Observable vs Java Stream
- [ ] P06.09 Cold vs hot observables
- [ ] P06.10 Subject
- [ ] P06.11 BehaviorSubject
- [ ] P06.12 ReplaySubject
- [ ] P06.13 AsyncSubject

## W24 · Composition

Track active inner subscriptions and whether completion is required.

**Practice** — Draw timelines for search, upload, ordered edits and submit. Compare joining two finite reads with combining changing filters.

**Ready when** — Choose a flattening operator per workflow and predict emissions.

- [ ] P06.14 pipe
- [ ] P06.15 map
- [ ] P06.16 filter
- [ ] P06.17 tap
- [ ] P06.18 flatMap
- [ ] P06.19 switchMap
- [ ] P06.20 mergeMap
- [ ] P06.21 concatMap
- [ ] P06.22 exhaustMap
- [ ] P06.23 forkJoin
- [ ] P06.24 combineLatest
- [ ] P06.25 zip

## W25 · Cancellation and recovery

Catch inside the inner request. Restrict automatic retries to safe operations.

**Practice** — Delay an old search, fail the next one, then recover. Navigate away during a request.

**Ready when** — Old results never overwrite new ones. Further searches survive errors and teardown runs.

- [ ] P06.26 debounceTime
- [ ] P06.27 distinctUntilChanged
- [ ] P06.28 catchError
- [ ] P06.29 retry
- [ ] P06.30 finalize
- [ ] P06.31 take and takeUntil
- [ ] P06.32 Subscription cleanup
- [ ] P06.33 Async pipe
- [ ] P06.34 Memory leaks
- [ ] P06.35 Request cancellation
- [ ] P06.36 Race conditions
- [ ] P06.37 Practical operator selection scenarios

## Start here before W23

RxJS is a JavaScript library for composing values over time. Angular HttpClient exposes observations of a request so a consumer can combine, transform and stop listening using the same vocabulary as form changes. An observer handles next, error and complete notifications. Error and completion are terminal. Unsubscribing triggers teardown without necessarily sending complete.

A cold HTTP observable typically starts per subscription. A hot producer can already be running when a listener arrives. A Subject multicasts live events. BehaviorSubject begins with a value and delivers the current value to a new active subscriber. ReplaySubject buffers a configured history. AsyncSubject sends the last value on completion if one exists.

A Java Stream typically pulls through a single-use pipeline. A promise settles once and has no built-in unsubscribe. Observables can emit synchronously or asynchronously, many times or never. A pipe builds a sequence of transformations. It does not itself subscribe.

~~~text
time           0    1    2    3    4    5
input          A---------B
request A      start-----stop...........late
request B                start-----done
switchMap                          B
mergeMap                           B----A
~~~

The later query replaces A under switchMap. With mergeMap both results can arrive. Neither guarantees rollback of a server transaction.

| Need | Operator | Failure to predict |
|---|---|---|
| Transform, select, observe | map, filter, tap | Returning a value from tap does not replace the emission |
| Latest search | debounceTime, distinctUntilChanged, switchMap | Cancels the old inner subscription only when the next value reaches switchMap |
| Independent uploads | mergeMap, historically flatMap | Completion order varies. Bound concurrency |
| Ordered saves | concatMap | A slow save delays subsequent writes |
| Ignore repeated submit during work | exhaustMap | Ignored clicks are lost. Enforce uniqueness in Spring |
| Final values of finite requests | forkJoin | A never-completing input prevents a final result |
| Live filters | combineLatest | Waits for each first value |
| Pair by position | zip | Faster side may accumulate a queue |
| Recover one search | catchError inside switchMap | An outer replacement may end the whole search |
| Retry a transient read | bounded retry | Resubscription can duplicate a write |
| Finish or leave | take, takeUntil, finalize | takeUntil needs a notifier emission. finalize also runs on cancellation |

Prefer the async pipe for template ownership or takeUntilDestroyed for an imperative Angular subscription tied to destruction. A hidden Ionic page may remain alive. Explicitly decide whether leaving should pause work.
