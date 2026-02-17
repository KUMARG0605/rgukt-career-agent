# RGUKT Career Support Agent

An AI-powered voice assistant built to help students of Rajiv Gandhi University of Knowledge Technologies (RGUKT) with career guidance, placement preparation, and interview coaching.

## Overview

This project consists of:
- **Backend**: A Python-based voice AI agent powered by LiveKit Agents framework
- **Frontend**: A Next.js React application providing the voice/video interface

## Features

- **Real-time Voice Interaction**: Natural voice conversations with AI-powered responses
- **Company Matching**: Finds eligible companies based on CGPA, branch, and backlog status
- **Interview Preparation**: Provides company-specific interview questions and coaching tips
- **Alumni Referrals**: Connects students with RGUKT alumni at target companies
- **Email Support**: Sends structured preparation materials via email
- **Knowledge Base Integration**: Accesses student data and placement statistics via Pinecone
- **Virtual Avatar**: Interactive avatar powered by Bey for visual engagement
- **Video & Screen Sharing**: Full multimedia support for enhanced interactions

## Tech Stack

### Backend
- **Framework**: LiveKit Agents
- **Speech-to-Text**: AssemblyAI (Universal Streaming)
- **LLM**: OpenAI GPT-4.1 Mini
- **Text-to-Speech**: Cartesia Sonic-3
- **Knowledge Base**: Pinecone Assistant
- **Voice Activity Detection**: Silero VAD
- **Avatar**: Bey Avatar
- **Noise Cancellation**: LiveKit BVC/BVCTelephony

### Frontend
- **Framework**: Next.js 15 with React 19
- **Real-time Communication**: LiveKit Client SDK
- **Styling**: Tailwind CSS 4
- **UI Components**: Radix UI
- **Animations**: Motion

## Prerequisites

- Python 3.13+
- Node.js 18+ / pnpm
- LiveKit Cloud account or self-hosted LiveKit server
- Pinecone API key
- OpenAI API key
- AssemblyAI API key
- Cartesia API key

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/rgukt-career-agent.git
cd rgukt-career-agent
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Install dependencies
pip install -e .
```

Create a `.env.local` file in the `backend` directory:

```env
LIVEKIT_URL=wss://your-livekit-url
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret
OPENAI_API_KEY=your-openai-key
ASSEMBLYAI_API_KEY=your-assemblyai-key
CARTESIA_API_KEY=your-cartesia-key
PINECONE_API_KEY=your-pinecone-key
ASSISTANT_NAME=your-pinecone-assistant-name
```

Run the agent:

```bash
python agent.py dev
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
pnpm install
```

Create a `.env.local` file in the `frontend` directory:

```env
LIVEKIT_URL=wss://your-livekit-url
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret
```

Run the development server:

```bash
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
rgukt-career-agent/
├── backend/
│   ├── agent.py          # Main agent implementation
│   ├── prompts.py        # Agent system prompts
│   └── pyproject.toml    # Python dependencies
│
├── frontend/
│   ├── app/              # Next.js app directory
│   │   ├── api/          # API routes (connection details)
│   │   └── (app)/        # Main app pages
│   ├── components/       # React components
│   │   ├── app/          # App-specific components
│   │   └── livekit/      # LiveKit UI components
│   ├── hooks/            # Custom React hooks
│   ├── lib/              # Utility functions
│   └── app-config.ts     # App configuration
│
└── README.md
```

## Configuration

### Frontend Customization

Edit `frontend/app-config.ts` to customize:

```typescript
export const APP_CONFIG_DEFAULTS: AppConfig = {
  companyName: 'RGUKT',
  pageTitle: 'RGUKT Career Support Agent',
  pageDescription: 'RGUKT Career Support Agent',
  supportsChatInput: true,
  supportsVideoInput: true,
  supportsScreenShare: true,
  logo: '/rgukt.png',
  accent: '#002cf2',
  startButtonText: 'Start call',
};
```

### Agent Customization

Modify `backend/prompts.py` to adjust the agent's behavior, knowledge scope, and conversation style.

## Usage Examples

### Company Matching
> "Which companies can I apply for with a 7.5 CGPA in CSE?"

### Interview Preparation
> "Help me prepare for Amazon SDE interview"

### Alumni Referrals
> "Find RGUKT alumni working at Google"

### Email Information
> "Send me Microsoft interview prep to my email"

## Capabilities

| Feature | Description |
|---------|-------------|
| Student Profile Analysis | Matches students with eligible companies |
| Interview Coaching | Provides company-specific preparation tips |
| Web Search | Real-time company news and hiring trends |
| Email Integration | Sends formatted preparation materials |
| Knowledge Base | Accesses RGUKT placement statistics |
| Voice Interaction | Natural conversational interface |
| Video Support | Face-to-face virtual sessions |

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Acknowledgments

- [LiveKit](https://livekit.io/) for the real-time communication framework
- [RGUKT](https://www.rgukt.ac.in/) for inspiring this project
- OpenAI, AssemblyAI, Cartesia, and Pinecone for their AI services
