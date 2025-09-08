from fastapi import FastAPI
from langchain_core.messages import HumanMessage
from app.agents.agents import agent
from app.schemas.agents import AgentState
from app.schemas.main import HealthResponse

app = FastAPI(
    title="Shopos Pro AI",
    description="AI Multi-agent ecommerce co-pilot",
    version="0.1.0",
    contact={
        "name": "Shopos Pro AI",
        "url": "https://shopos.pro",
    },
    license={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    docs_url="/docs",
    redoc_url="/redoc",
)

@app.get("/health", summary="Check the health of the server", response_model=HealthResponse)
async def root():
    return HealthResponse(status="ok")

@app.post('/{message}')
async def process_message(message: str):
    for update in agent.stream(
        input=AgentState(
            messages=[
                HumanMessage(content=message)
            ]
        ),
        config={
            "configurable": {
                "thread_id": 51
            }
        },
        stream_mode='custom'
    ):
        print(update)
        print('\n\n')