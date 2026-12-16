# Ionic and mobile development

[Phase 8 course](../Courses-To-Take-First.md) · [Reading](https://ionicframework.com/docs/angular/lifecycle) · [Project](../Hands-On/README.md)

## W28 · Mobile shell

Cached pages may enter repeatedly without construction.

**Practice** — Trace the WebView, bridge and page stack on paper. Compare a NativeScript screen and simulate returning from details.

**Ready when** — Predict initialization and page entry logs on return.

- [ ] P08.01 What Ionic is
- [ ] P08.02 Ionic vs Angular
- [ ] P08.03 Ionic vs React Native
- [ ] P08.04 Ionic vs NativeScript
- [ ] P08.05 Hybrid vs native applications
- [ ] P08.06 WebView
- [ ] P08.07 Cordova
- [ ] P08.08 Capacitor
- [ ] P08.09 Native plugins
- [ ] P08.10 Ionic navigation
- [ ] P08.11 Ionic components
- [ ] P08.12 Ionic lifecycle hooks
- [ ] P08.13 Angular lifecycle vs Ionic lifecycle
- [ ] P08.14 ionViewWillEnter
- [ ] P08.15 ionViewDidEnter

## W29 · Device boundaries

A push token addresses an installation. It cannot authenticate a doctor.

**Practice** — Diagram camera permission, file URI, upload, offline failure and push registration. Stub denied access.

**Ready when** — Explain recovery after denial and how logout unlinks a device.

- [ ] P08.16 Ionic Storage
- [ ] P08.17 Camera integration
- [ ] P08.18 File handling
- [ ] P08.19 Image uploading
- [ ] P08.20 Network connectivity
- [ ] P08.21 Push notifications
- [ ] P08.22 Firebase Cloud Messaging
- [ ] P08.23 Mobile application architecture
- [ ] P08.24 NativeScript and OpenTok boundaries

## Recover the mobile mental model

Ionic supplies mobile UI components and navigation. Angular supplies templates, DI and application structure. A hybrid build can host the web app inside a native WebView. Cordova and Capacitor expose device capabilities through native bridges. NativeScript and React Native instead render native controls. Porting a template does not automatically port permissions or native file paths.

A routed page can stay on the stack while hidden. ngOnInit initializes the instance. ionViewWillEnter runs before entry and ionViewDidEnter after the transition. Refresh stale data before entry, delay heavy visual work until after entry and stop visible-only work when leaving. Ionic Storage is a persistence abstraction. Its name alone says nothing about encryption. Compare the [actual implementation](../Graduation-Project-Review/README.md) with a separate Capacitor design.
