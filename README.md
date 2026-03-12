

## 实现结构
Demo_ai_service
│
├── app/
│
│   ├── config/
│   │   └── settings.py
│
│   ├── graph/
│   │   ├── builder.py
│   │   ├── nodes.py
│   │   └── state.py
│
│   ├── services/
│   │   └── ticket_service.py
│
│   ├── prompts/
│   │   └── prompts.py
│
│   ├── __init__.py
│   └── llm.py
│
├── api/
│   └── server.py
│
├── langgraph.json
├── requirements.txt
├── README.md
└── .env