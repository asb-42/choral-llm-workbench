# Choral LLM Workbench - NestJS Backend

## 🎯 Project Overview

Professional choral music analysis application with local LLM integration, real-time audio synthesis, and modern web architecture.

## 🏗️ Architecture

### Backend (NestJS)

- **Framework**: NestJS with TypeScript
- **AI Integration**: Local Ollama for music analysis
- **Audio Processing**: Web Audio API + Tone.js
- **MusicXML Parsing**: xml2js with TypeScript support
- **Real-time Features**: WebSockets for live updates
- **API Documentation**: Swagger UI at `/docs`

### Deployment

- **Desktop App**: Pinokio one-click installer
- **PWA Ready**: Progressive Web App support
- **Local First**: No cloud dependencies
- **Cross Platform**: Windows, macOS, Linux

## 🚀 Quick Start

### Prerequisites

```bash
# Node.js (>=18.0.0) or Bun
node --version

# Ollama (for local LLM)
ollama --version
```

### Installation

```bash
cd backend

# Using npm
npm install
npm run start:dev

# Using bun
bun install
bun run start:dev
```

The API will be available at `http://localhost:3000` and Swagger docs at `http://localhost:3000/docs`.

## 📁 Backend Structure

```
backend/
├── src/
│   ├── app.module.ts        # Main application module
│   ├── main.ts              # Application entry point
│   ├── llm/                 # LLM integration module
│   │   ├── harmonize.controller.ts   # Harmonization endpoints
│   │   ├── harmonize.service.ts      # Harmonization logic
│   │   ├── harmonize.module.ts       # Harmonization module
│   │   ├── llm.controller.ts         # LLM model endpoints
│   │   └── llm.module.ts             # LLM module
│   └── score/               # Score module
│       ├── score.controller.ts       # Score endpoints
│       └── score.module.ts           # Score module
├── test/                    # Test files
│   ├── harmonize.service.spec.ts     # Unit tests
│   └── harmonize.e2e.spec.ts         # E2E tests
├── public/                  # Static files
├── package.json
├── tsconfig.json            # TypeScript configuration
└── .eslintrc.json           # ESLint configuration
```

## 🔧 Development

### Available Scripts

```bash
npm run start          # Production server
npm run start:dev      # Development with hot reload
npm run build          # Build for production
npm run test           # Run Jest tests
npm run test:watch     # Watch mode
npm run test:cov       # Coverage report
npm run lint           # ESLint
npm run typecheck      # TypeScript checking
npm run format         # Prettier formatting
```

## 🎵 API Endpoints

### Harmonization (`/api/harmonize`)

- `POST /api/harmonize` - Generate harmonization for a score
- `POST /api/harmonize/undo` - Undo last harmonization
- `POST /api/harmonize/redo` - Redo last undone harmonization
- `POST /api/harmonize/generate-audio-per-voice` - Generate per-voice audio
- `GET /api/harmonize/preview?scoreId=...` - Preview score order
- `POST /api/harmonize/reorder-measures` - Reorder measures

### LLM (`/api/llm`)

- `GET /api/llm/models` - List available LLM models

### Score (`/api/score`)

- `GET /api/score` - Get all scores
- `GET /api/score/health` - Health check

## 🤖 AI Integration

### Ollama Setup

The backend uses Ollama for local LLM inference. The harmonization service executes:

```bash
ollama eval <model> --json '<input>'
```

### Available Models

- **mistral-7b** - Default model for harmonization
- **ollama-default** - Fallback model

### Configuration

Set the model in `harmonize.service.ts`:

```typescript
private defaultModel: string = 'mistral-7b';
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
npm test

# Run with coverage
npm run test:cov

# Run e2e tests
npm run test:e2e

# Watch mode
npm run test:watch
```

### Test Structure

- Unit tests are co-located with source files (`*.spec.ts`)
- E2E tests are in the `test/` directory
- Tests mock `child_process.execSync` to avoid needing Ollama during testing

## 📝 Recent Updates

### Fixed Issues

- **Module imports**: Removed references to non-existent modules (AudioModule, AiModule, MusicModule)
- **ScoreController**: Simplified to remove dependencies on missing services
- **TypeScript configuration**: Added proper `tsconfig.json`
- **ESLint configuration**: Added `.eslintrc.json` with TypeScript support
- **Swagger documentation**: Fixed `SwaggerModule.createDocument` usage
- **Package dependencies**: Added `@nestjs/swagger`, `rimraf`, removed duplicate `web-audio-api`

### Code Quality

- All TypeScript errors resolved
- ESLint passes with no warnings
- All 7 tests pass

## 📦 Dependencies

### Production

- `@nestjs/common`, `@nestjs/core` - NestJS framework
- `@nestjs/swagger` - API documentation
- `@nestjs/websockets`, `@nestjs/platform-socket.io` - WebSocket support
- `axios` - HTTP client
- `xml2js` - MusicXML parsing
- `tone`, `web-audio-api` - Audio processing
- `class-validator`, `class-transformer` - DTO validation

### Development

- `typescript` - TypeScript compiler
- `jest`, `ts-jest` - Testing framework
- `eslint`, `prettier` - Code quality
- `ts-node`, `ts-loader` - TypeScript execution

## 🔒 Storage

The application stores data in the `storage/` directory:

- `storage/undo_redo/` - Undo/redo state JSON files
- `storage/scores/` - MusicXML score files
- `storage/voices/` - Per-voice audio files

## 📜 License

MIT License - see LICENSE file for details.
