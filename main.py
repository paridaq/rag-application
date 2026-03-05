
import logging
from fastapi import FastAPI
import inngest
import inngest.fast_api
from dotenv import load_dotenv
import uuid
import os
import datetime
from inngest.experimental import ai

load_dotenv(
)

inngest_client = inngest.Inngest(
    app_id ="rag-agent",
    logger=logging.getLogger("uvicorn"),
    is_production=False,
    serializer=inngest.PydanticSerializer()
)
@inngest_client.create_function(
    fn_id="RAg:Ingest pdf",
    trigger=inngest.TriggerEvent(event = "rag/ingest_pdf")
)
async def rag_ingest_pdf(ctx:inngest.Context):
    return {"hello":"world"}

app = FastAPI()
inngest.fast_api.serve(app,inngest_client,[rag_ingest_pdf])


def main():
    import uvicorn
    print("Starting RAG Agent server...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()









