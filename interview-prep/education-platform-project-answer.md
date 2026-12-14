# Walk me through your most recent project and what you built

My most recent project was a data migration for an education platform. The existing application was a monolith, and we were moving its data into a new application built from microservices. I built a workflow across several of those services that reads from the legacy database, maps and validates the records against the new data model, and routes them to the right services and databases. The workflow also reports records that need further investigation or correction, so we can deal with them rather than silently moving incorrect data.

The education platform has nearly 300 services that support different parts of the business. I worked on upgrading several of those services from older Java and Spring Boot versions to newer ones. This meant updating dependencies, fixing code affected by the changes, and testing each service to make sure it still worked with the rest of the platform. The upgrades were made to address security issues in the older versions.

## Follow-up points to explain in an interview

- Which records the migration workflow validates, and what happens when validation fails.
- How the workflow maps a legacy record to the new data model and chooses the destination service.
- How it records failures and lets the team investigate or correct them.
- Which upgrade changes required code or dependency changes, and how the tests verified compatibility.

Keep the scale as "nearly 300 services" only when describing the wider education platform. Do not imply the migration workflow itself spans all of them.
