## Separation of Data Access and Presentation

**Decision:** Database functions should retrieve, insert, update or delete data without directly handling user input or terminal presentation.

**Context:** The original application tracker combined database retrieval and terminal output within `get_all_applications()`.

**Reasoning:** Eden will have multiple consumers of application data, including terminal commands, analytics and an AI-powered career assistant. These components must be able to retrieve data independently of its presentation.

**Benefits:** Improved modularity, reusability, maintainability and testability.

**Trade-off:** Presentation logic must be implemented separately by the components responsible for interacting with the user.