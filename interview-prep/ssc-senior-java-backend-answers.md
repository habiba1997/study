# Senior Java Backend Engineer application answers

Source: Habiba's pasted SSC HR Solutions application, 14 December 2026. These are the answers as pasted. The yes/no screening choices were not present in the pasted text. Salary, notice period, and contact details are deliberately omitted from this public repository.

## Walk me through your last project and what you built.

My most recent project was a data migration for an education platform. The existing application was a monolith, and we were moving its data into a new application built from microservices. I built a workflow across several of those services that reads from the legacy database, maps and validates the records against the new data model, and routes them to the right services and databases. The workflow also reports records that need further investigation or correction, so we can deal with them rather than silently moving incorrect data.

The education platform has nearly 300 services that support different parts of the business. I worked on upgrading several of those services from older Java and Spring Boot versions to newer ones. This meant updating dependencies, fixing code affected by the changes, and testing each service to make sure it still worked with the rest of the platform. The upgrades were made to address security issues in the older versions.

## How long have you worked with Java and Spring Boot, and what have you built?

I have worked with Java since joining Integrant in December 2020. My first project was for a global manufacturing client, where I helped modernize an enterprise system used to manage operations across its factories, moving parts of the legacy application toward a more modular, event-driven architecture. I built backend features in Java and Spring and worked with Kafka and Redis.

For a recent and different client in education sector, I worked on a large microservices platform. I upgraded services from older Java and Spring Boot versions to newer ones for security and maintainability, and added unit and integration tests to check that they still worked after the upgrades. More recently, I built part of a workflow across multiple services to move data from the client’s legacy application into the new platform. The workflow maps and validates records before routing them to the appropriate services and databases, and reports records that need investigation or correction.

## Have you built anything with Kafka? What was it for?

Yes. I have worked with Kafka in backend systems, including an event-driven factory management platform and later service integration work. I have used it to move work between components without requiring every step to happen in one synchronous request.

## How do you use caching, and when do you avoid it?

I use caching when the same data is requested often and does not need to be updated immediately. Before adding a cache, I check whether it will actually make those requests faster and how we will keep the cached value up to date meaning when it need to be invalidated and how often. I avoid caching data that changes frequently or where an old value could lead to an incorrect transaction or decision.

## What happens if a Kafka consumer processes the same message twice? How do you design for it?

A Kafka consumer can process the same message twice. For example, it may update the database but fail before committing its offset, so Kafka delivers the message again.I would make the handler idempotent, meaning that receiving the message again would not apply the same change twice. Each business operation would have a stable identifier. The consumer would check whether that identifier had already been processed and skip it if so. Otherwise, it would save the identifier and the business change in the same database transaction, so both succeed or both fail. I might alsoo record repeated failures for investigation

## Do you have hands-on experience with Kafka or a similar event-streaming platform?

Yes, I have used Kafka and RabbitMQ in backend systems
