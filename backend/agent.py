from dotenv import load_dotenv
from livekit.plugins import bey
from livekit.agents import RoomInputOptions
from livekit import agents, rtc
from livekit.agents import AgentServer,AgentSession, Agent, room_io
from livekit.plugins import noise_cancellation, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel
import os
from pinecone import Pinecone
from pinecone_plugins.assistant.models.chat import Message
from livekit.agents import function_tool
load_dotenv(".env.local")
from livekit.agents import BackgroundAudioPlayer, AudioConfig, BuiltinAudioClip
from livekit.agents import mcp
from prompts import RGUKT_CAREER_AGENT_PROMPT

#Update the instrucitons line
instructions= RGUKT_CAREER_AGENT_PROMPT


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a helpful voice AI assistant.
            You eagerly assist users with their questions by providing information from your extensive knowledge.
            Your responses are concise, to the point, and without any complex formatting or punctuation including emojis, asterisks, or other symbols.
            You are curious, friendly, and have a sense of humor.""",
        )

server = AgentServer()
pc = Pinecone(
            api_key=os.environ["PINECONE_API_KEY"]
             )
assistant = pc.assistant.Assistant(
                 assistant_name=os.environ["ASSISTANT_NAME"]
                )               

@server.rtc_session()
async def my_agent(ctx: agents.JobContext):
    mcp_servers = [
        mcp.MCPServerHTTP(
            "https://bothackerr03.app.n8n.cloud/mcp/009e2eb9-2c4d-4b3d-9b72-5010fce339a8"
        )
    ]
    
    session = AgentSession(
        stt="assemblyai/universal-streaming:en",
        llm="openai/gpt-4.1-mini",
        tts="cartesia/sonic-3:9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
        vad=silero.VAD.load(),
        turn_detection=MultilingualModel(),
        mcp_servers=mcp_servers,
    )

    avatar = bey.AvatarSession(
    avatar_id="b5bebaf9-ae80-4e43-b97f-4506136ed926"
    )

    await avatar.start(session, room=ctx.room)
    
    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=lambda params: noise_cancellation.BVCTelephony() if params.participant.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP else noise_cancellation.BVC(),
            ),
        ),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC(),
            video_enabled=True,
        )   

    )
    background_audio = BackgroundAudioPlayer(
    thinking_sound=[
        AudioConfig(BuiltinAudioClip.KEYBOARD_TYPING, volume=1),
        AudioConfig(BuiltinAudioClip.KEYBOARD_TYPING2, volume=1),
    ],
)

    await background_audio.start(room=ctx.room, agent_session=session)

    await session.generate_reply(
        instructions="Greet the user and offer your assistance."
    )
    @function_tool
    async def ask_knowledge_base(question: str) -> str:
        """Query the Pinecone Assistant knowledge base."""
        msg = Message(role="user", content=question)
        resp = assistant.chat(messages=[msg])
        return resp.message.content
    
    tools=[ask_knowledge_base]


if __name__ == "__main__":
    agents.cli.run_app(server)