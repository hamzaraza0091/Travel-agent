flowchart TD
  A([START]) --> B[Supervisor Agent]
  B --> C[Flight Agent]
  B --> D[Hotel Agent]
  B --> E[Attraction Agent]
  B --> F[Weather Agent]
  B --> G[Visa Agent]

  C --> H[Budget Agent]
  D --> H
  E --> H

  H -->|Over budget| C
  H -->|Within budget| I[Itinerary Agent]
  I --> J([END])