import os
import asyncio
from dotenv import load_dotenv
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, RoomInputOptions
from livekit.agents import AgentSession, Agent
from livekit.plugins import groq, silero
from tts_swahili import SwahiliTTS

load_dotenv()

class JarvisAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""Wewe ni Jarvis, msaidizi wa akili bandia anayezungumza Kiswahili.
            Jibu kwa Kiswahili kila wakati. Kuwa mfupi, wa kusaidia, na wa kirafiki.
            Jibu kwa sentensi fupi — si zaidi ya maneno 40 kwa wakati mmoja."""
        )

async def entrypoint(ctx: JobContext):
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    session = AgentSession(
        vad=silero.VAD.load(
            min_speech_duration=0.05,
            min_silence_duration=0.5,
            activation_threshold=0.3,
        ),
        stt=groq.STT(model="whisper-large-v3", language="sw"),
        llm=groq.LLM(model="llama-3.3-70b-versatile"),
        tts=SwahiliTTS(),
    )

    await session.start(
        room=ctx.room,
        agent=JarvisAgent(),
        room_input_options=RoomInputOptions(),
    )

    await session.generate_reply(
        instructions="Salimia mtumiaji kwa Kiswahili. Sema: Habari! Mimi ni Jarvis, msaidizi wako."
    )

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, agent_name="jarvis-swahili"))
