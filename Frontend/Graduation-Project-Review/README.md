# Doctor app walkthrough

Read alongside the [original revision plan](../../Angular-React-Interview-Plan.md). Links pin the reviewed revision. Use synthetic records and fake integrations in a separate sandbox. This is a static client review. It cannot establish production use, individual authorship, working remote services or a complete patient-side booking flow.

Trace three journeys first. Follow startup through login and persisted state, patient list through vitals, then availability through slot display. Treat media and mobile integrations as recall practice.

## 1. [Application startup](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/app.component.ts)

The constructor starts initializeApp. Platform readiness gates native UI setup. A token expiry check precedes restoring cached data and navigating home.

**Rebuild.** A three-second splash timer cannot prove readiness. Derive loading state from initialization.

**Try it.** Delay storage by five seconds.

**Does a timer order promises?** No. Storage can settle after the timer fires.

## 2. [Dependency injection](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/app.module.ts)

The root NgModule imports Ionic, storage and HTTP and registers providers that consumers request through constructors.

**Rebuild.** For a standalone rebuild use application providers and isolate device APIs behind tokens.

**Try it.** Inject a fake camera in a test.

**What controls sharing?** The injector that resolves the provider owns the instance. A nearer provider can shadow it.

## 3. [Routing and lazy loading](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/app-routing.module.ts)

An empty URL redirects to cover. Dynamic loadChildren imports split login and home. PreloadAllModules may fetch chunks after navigation.

**Rebuild.** Use route configuration with loadComponent for independent screens. Preloading everything may waste data.

**Try it.** Compare a cold visit with preloading disabled.

**Why is a lazy chunk already downloaded?** Preloading can fetch it before the first visit.

## 4. [Feature modules](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/home.module.ts)

Home groups screens and child paths including patient-profile and video/:id. Angular matches a path before rendering its component.

**Rebuild.** A broad home bundle couples unrelated features. Split by journey and validate route inputs.

**Try it.** Sketch separate patient and consultation routes.

**Is an ID sufficient to open a record?** Only after server-side access checks.

## 5. [Login](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/login-signup/login/login.component.ts)

Credentials go to Login. Its subscription sets a token before a nested doctor lookup populates state and navigation follows.

**Rebuild.** Nested subscriptions split error handling. Compose the dependent calls and reset partial state on failure.

**Try it.** Make doctor lookup fail after login succeeds.

**Why sequence these calls?** The second request needs the first result.

## 6. [Token persistence](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/services/datastorage/datastorage.service.ts)

Ionic Storage writes token, doctor and patientList. Promise-based reads restore values. clear writes null to these keys.

**Rebuild.** Minimize cached data, avoid password persistence and await deletion before switching accounts. Use platform-protected credentials where appropriate.

**Try it.** Simulate logout followed by immediate restart.

**Is this browser localStorage?** Ionic Storage abstracts its driver. These calls alone do not prove the underlying store.

## 7. [Shared application state](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/services/datastream/datastreaming.service.ts)

The service holds the current doctor and patient list, forwards selected writes to storage and exposes clearData for logout.

**Rebuild.** Mutable arrays can leak stale data across screens. Expose immutable snapshots and clear per-account state together.

**Try it.** Switch between two synthetic doctors.

**Does a singleton survive restart?** Only persisted data can be restored into the new instance.

## 8. [Profile editing](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/profile/profile.component.ts)

DataSet reads shared profile fields. Saving calls editDoctorProfile and updates shared data.

**Rebuild.** Isolate form drafts from the saved model. Bind a typed form and surface failed saves.

**Try it.** Reject an edit and retain input.

**Why separate draft state?** Other screens should see only confirmed edits.

## 9. [Camera and files](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/profile/profile.component.ts)

An Ionic action sheet selects a source. Camera.getPicture returns a reference. Native file APIs resolve and copy it and WebView conversion provides a display URL.

**Rebuild.** Platform path handling inside the page complicates tests. Wrap Capacitor camera and filesystem calls in adapters.

**Try it.** Fake permission denial and picker cancellation separately.

**Why convert the path?** The WebView cannot necessarily display a raw device file URI.

## 10. [Image upload](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/profile/profile.component.ts)

The profile component prepares a file, calls postProfileImage and updates shared profile image state.

**Rebuild.** Separate preview from confirmed avatar and clean up temporary files on cancel or completion.

**Try it.** Force upload failure after preview.

**What proves upload success?** A successful server response and a subsequently retrievable asset.

## 11. [Patient management](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/home.page.ts)

An alert collects a mobile number. addPatient sends it and the error handler shows another alert.

**Rebuild.** Avoid logging identifiers. Validate format locally and handle duplicate associations on the server.

**Try it.** Simulate a duplicate submission.

**Does this establish full CRUD?** It establishes an add operation only.

## 12. [Patient list and lifecycle](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/patientList/patient-list.component.ts)

ionViewWillEnter requests records on entry. The subscription populates a list, local filtering narrows it and selection passes data before navigation.

**Rebuild.** Refreshes can overlap. Cancel stale requests and track rows by ID.

**Try it.** Navigate away and back before the first reply.

**Why avoid relying solely on ngOnInit?** Ionic may reuse the existing page on return.

## 13. [REST and RxJS](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/HttPService/http.service.ts)

HttpClient returns an observable. getPatientList flattens an array into row emissions and maps positional fields into patientData.

**Rebuild.** Replace any and positional coupling with validated named DTOs. Preserve the array when rendering a list.

**Try it.** Trace zero, one and two rows through the pipeline.

**What arrives for an empty array?** Flattening emits no patient before completion. A list consumer may need an explicit empty value.

## 14. [Patient profile](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/patient-profile/patient-profile.component.ts)

ngOnInit retrieves the selected patient from the interaction service. The template displays name, age and contact details.

**Rebuild.** In-memory selection is fragile on reload. Resolve an authorized record by route ID and remove personal data logs.

**Try it.** Open a fresh deep link without prior selection.

**Why does back navigation hide this issue?** The service may still hold the selected object.

## 15. [Medical information and vitals](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/patient-profile/patient-profile.component.ts)

getPatientVitals uses the patient ID and maps the first result into labels including weight, height, BMI and bone density.

**Rebuild.** Index zero assumes a record exists and implies an ordering. Define ordering and display missing values explicitly.

**Try it.** Test an empty result and a legitimate zero.

**Is the first result necessarily latest?** Only an explicit API ordering contract establishes that.

## 16. [Cross-screen communication](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/services/datacommunication/interaction.service.ts)

Subjects carry patient selection, thread information and schedule IDs through next and observable views.

**Rebuild.** Transient events and current values have different lifetimes. Use route IDs for durable navigation.

**Try it.** Subscribe after selecting a schedule.

**Why BehaviorSubject?** It supplies the current value to a late subscriber while active.

## 17. [Doctor availability](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/appointment/doctor-add-appointment/doctor-add-appointment.component.ts)

Editable cards capture time windows. Formatting precedes postDoctorAppointmnets. Returned schedule references pass through a shared service.

**Rebuild.** Use typed FormArray controls, explicit time zones and server overlap checks.

**Try it.** Reject overlapping intervals and an end before start.

**Does posting availability book a patient?** No. It defines windows for later allocation.

## 18. [Generated slots](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/appointment/doctor-added-appointments/doctor-added-appointments.component.ts)

ionViewDidEnter listens for schedule IDs and fetches slots per ID into cards.

**Rebuild.** The inner id shadows the outer ID in id.id === id. Deduplicate by a stable key and avoid accumulating subscriptions on re-entry.

**Try it.** Send repeated IDs and reverse response order.

**Why is the predicate suspect?** It compares a property to its own containing value instead of the target key.

## 19. [Doctor schedule](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/appointment/doctor-schedule/doctor-schedule-1.component.ts)

getDoctorSchedule supplies appointments. A date service formats and classifies them before selection and navigation.

**Rebuild.** Keep comparison on normalized timestamps and formatting at the boundary.

**Try it.** Test an appointment spanning midnight.

**Why avoid sorting display strings?** Localized strings need not preserve chronological order.

## 20. [Slot availability](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/appointment/doctor-slots/doctor-slot.component.ts)

getDoctorAppointmentSLots retrieves slots for a schedule. The HTTP mapper reads booked data and resolves patient IDs against cached entries.

**Rebuild.** Normalize the wire flag once and tolerate missing cached patients. Recheck availability at write time.

**Try it.** Render open, reserved and unknown-patient slots.

**Can two clients see the same open slot?** Yes. A transactional server constraint must decide competing writes.

## 21. [Appointment actions](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/appointment/doctor-appointments/doctor-appointments.component.ts)

The router navigates to video with fixed numeric arguments.

**Rebuild.** Document the meaning of each argument and obtain authorized session context separately.

**Try it.** Test an unsupported route value.

**Do these constants prove a live booking workflow?** No. They show navigation choices.

## 22. [Conversations](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/conversations/conversations.component.ts)

Inbox and sent choices signal child content. The new conversation flow selects a patient and passes selection to the composer.

**Rebuild.** Prefer explicit inputs and outputs for local coordination over shared event buses.

**Try it.** Switch tabs twice and count refreshes.

**What state belongs in the URL?** A shareable tab or resource ID, with access enforced on the server.

## 23. [Inbox pagination](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/conv-list/conv-list.component.ts)

Inbox and sent calls use offsets. Thread selection fetches replies and passes message state to chat.

**Rebuild.** Offset pages can shift under inserts. Deduplicate by thread ID and prefer a stable cursor where supported.

**Try it.** Insert a thread between page loads.

**Why can getInbox return a scalar?** Its unseeded reduce returns the sole mapped object for one item. defaultIfEmpty handles only zero.

## 24. [New message](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/message/message.component.ts)

The composer uses the current doctor and selected recipient to postThread and hand off conversation state.

**Rebuild.** Make pending and failed sends explicit. Use a server-supported idempotency key for retries.

**Try it.** Simulate a timeout after acceptance.

**Why avoid blind resubmission?** The original write may already have committed.

## 25. [Chat and subscriptions](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/chat/chat.component.ts)

ionViewWillEnter subscribes to shared messages. The page also uses ionViewDidEnter, getReplies and postReply for the visible conversation.

**Rebuild.** Awaiting subscribe does not await an emission. End visibility-bound listeners on leave and component-owned streams on destruction.

**Try it.** Enter twice and observe one update per event.

**Is this proof of WebSockets?** No. REST calls and local emissions alone do not establish a socket transport.

## 26. [Chat media](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/home/chat/chat.component.ts)

Camera or audio capture supplies files for UplaodingMediaMsg. Audio listeners support playback.

**Rebuild.** Separate recording, transfer and playback. Release listeners and resources on exit.

**Try it.** Leave while audio plays.

**Why might a detached view stay alive?** A retained event handler can still reference its component.

## 27. [Video calls](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/appointment/video/video.component.ts)

Android permission checks and OpenTok APIs support session connection, publishing local media, subscribing to remote streams and disconnecting.

**Rebuild.** Keep session authorization on the server, issue short-lived grants and make cleanup safe after partial setup.

**Try it.** Fake denial, remote disconnect and repeated cleanup.

**How do publisher and subscriber differ?** One sends local tracks and the other receives remote tracks.

## 28. [Push notifications](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/app.component.ts)

FCM onNotification supplies events. The HTTP service also provides editFCMToken to associate device delivery with an account.

**Rebuild.** Handle token rotation and account changes. Keep sensitive details out of push payloads.

**Try it.** Model foreground delivery and a tap after logout.

**Is an FCM token a login token?** It targets a messaging installation and cannot establish user authorization.

## 29. [Connectivity](https://github.com/habiba1997/Graduation-Project-Doctor/blob/a772b83ea8b5e13dcca12700a8ca390cb1ea8395/src/app/services/Network/network.service.ts)

The native network wrapper subscribes to connect and disconnect events and exposes cleanup.

**Rebuild.** Connection status is advisory. Handle API timeouts independently and bound retries.

**Try it.** Keep Wi-Fi connected while the mock API fails.

**Does a connected event guarantee success?** It gives no guarantee about DNS, the API or authorization.
