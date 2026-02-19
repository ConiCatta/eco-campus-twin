# Project Constitution: Gemini

## Behavior Rules
1. **Determinism:** All actions must be reproducible.
2. **Integrity:** Maintain the "Eco Campus Twin" data integrity.
3. **Observation:** Monitor system state continuously.

## Data Schemas

### Eco Campus Twin
```json
{
  "eco_campus_twin": {
    "classrooms": [
      {
        "id": "aula_01",
        "name": "Aula 1",
        "type": "lecture_hall",
        "capacity": 30,
        "sensors": [],
        "status": "active"
      },
      {
        "id": "aula_02",
        "name": "Aula 2",
        "type": "laboratory",
        "capacity": 20,
        "sensors": [],
        "status": "active"
      },
      {
        "id": "aula_03",
        "name": "Aula 3",
        "type": "seminar_room",
        "capacity": 15,
        "sensors": [],
        "status": "active"
      },
      {
        "id": "aula_04",
        "name": "Aula 4",
        "type": "standard_classroom",
        "capacity": 25,
        "sensors": [],
        "status": "active"
      },
      {
        "id": "aula_05",
        "name": "Aula 5",
        "type": "computer_lab",
        "capacity": 25,
        "sensors": [],
        "status": "active"
      }
    ]
  }
}
```
