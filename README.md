# RAG Multimodal System - Professional Frontend

A production-ready frontend for a Retrieval-Augmented Generation (RAG) system supporting parallel execution of up to 5 LLM models simultaneously with multimodal document ingestion.

## 🚀 Features

### Core Capabilities
- **Parallel LLM Execution**: Query up to 5 models simultaneously (GPT-4, Gemini, Claude, Llama, Mistral)
- **Real-time Response Comparison**: Side-by-side comparison with multiple view modes (Grid, List, Tabs)
- **Multimodal Document Support**: Text, PDF, Word, images, and audio files
- **Advanced Parameter Controls**: Fine-tune temperature, top-p, frequency penalty, max tokens, and top-K retrieval
- **Vector Search**: Retrieved context chunks with relevance scores
- **Evaluation System**: Performance testing with custom test sets and metrics visualization

### UI/UX Highlights
- **Modern Design**: Clean, professional interface with Tailwind CSS
- **Smooth Animations**: Framer Motion powered transitions and interactions
- **Responsive Layout**: Mobile-first design that works on all devices
- **Real-time Feedback**: Toast notifications and loading states
- **Dark Mode Ready**: Extensible theming system

## 📋 Technology Stack

| Category | Technology |
|----------|-----------|
| **Framework** | Next.js 14 with App Router |
| **Language** | TypeScript 5.x (strict mode) |
| **UI Library** | React 18.2+ |
| **Styling** | Tailwind CSS 3.x |
| **Animation** | Framer Motion 11.x |
| **State Management** | Zustand 4.x |
| **API Integration** | TanStack Query 5.x + Axios |
| **Icons** | Lucide React |
| **Charts** | Recharts |
| **File Upload** | React Dropzone |

## 🏗️ Project Structure

```
# RAG Multimodal System - Frontend

Professional frontend UI for a RAG (Retrieval-Augmented Generation) Multimodal System built with Next.js 14, TypeScript, and React.

## Features

- **Parallel Model Execution**: Query up to 5 LLM models simultaneously (GPT-4, GPT-3.5, Gemini, Claude 3, Llama 3, Mistral)
- **Multimodal Document Upload**: Support for PDF, DOCX, TXT, PNG, JPG, WAV, MP3
- **Advanced Parameter Controls**: Fine-tune temperature, top-p, frequency penalty, max tokens, and top-k
- **Real-time Response Comparison**: Side-by-side view of responses from different models
- **Upload Dashboard**: Drag-and-drop file upload with progress tracking and document management
- **Settings Panel**: API key management, default parameters, vector index management
- **Evaluation Dashboard**: Test set upload and performance metrics visualization
- **Dark Mode Support**: Professional light and dark themes with smooth transitions
- **Responsive Design**: Mobile-first design with Tailwind CSS
- **Smooth Animations**: Framer Motion for professional UI interactions

## Color Palette

### Light Mode (Default)
- **Primary Blue 600**: `#2563EB` - Buttons, links, accents
- **Secondary Purple 600**: `#7C3AED` - Secondary actions, badges
- **Accent Green 500**: `#10B981` - Success states, confirmations
- **Background Gray 50**: `#F9FAFB` - Page background
- **Surface White**: `#FFFFFF` - Card, modal backgrounds
- **Text Primary Gray 900**: `#111827` - Headings, body text
- **Text Secondary Gray 500**: `#6B7280` - Labels, descriptions
- **Border Gray 200**: `#E5E7EB` - Dividers, card borders

### Dark Mode
- **Primary Blue 500**: `#3B82F6`
- **Secondary Purple 500**: `#8B5CF6`
- **Accent Green 400**: `#34D399`
- **Background Slate 900**: `#0F172A`
- **Surface Slate 800**: `#1E293B`
- **Text Primary Slate 100**: `#F1F5F9`
- **Text Secondary Slate 400**: `#94A3B8`
- **Border Slate 700**: `#334155`

### Gradient Accents
- **Purple**: `linear-gradient(135deg, #667eea 0%, #764ba2 100%)`
- **Pink**: `linear-gradient(135deg, #f093fb 0%, #f5576c 100%)`
- **Blue**: `linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)`
- **Green**: `linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)`

## Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript 5.3.3
- **UI Library**: React 18
- **Styling**: Tailwind CSS 3.4.1
- **Animation**: Framer Motion 11.0.8
- **State Management**: Zustand 4.5.2
- **Data Fetching**: TanStack Query 5.28.4
- **HTTP Client**: Axios 1.6.7
- **Charts**: Recharts 2.12.2
- **Icons**: Lucide React 0.344.0
- **Notifications**: Sonner 1.4.3
- **File Upload**: React Dropzone 14.2.3

## Installation

```bash
npm install
```

## Development

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to view the application.

## Build

```bash
npm run build
npm start
```

## Animation Patterns

### Page Transitions
```typescript
import { motion } from 'framer-motion';
import { pageVariants, pageTransition } from '@/lib/animations';

<motion.div
  variants={pageVariants}
  initial="initial"
  animate="animate"
  exit="exit"
  transition={pageTransition}
>
  {/* Page content */}
</motion.div>
```

### Button Interactions
```typescript
import { buttonHover, buttonTap } from '@/lib/animations';

<motion.button
  whileHover={buttonHover}
  whileTap={buttonTap}
>
  Submit Query
</motion.button>
```

### List Stagger
```typescript
import { containerVariants, itemVariants } from '@/lib/animations';

<motion.div variants={containerVariants} initial="initial" animate="animate">
  {items.map(item => (
    <motion.div key={item.id} variants={itemVariants}>
      {item.content}
    </motion.div>
  ))}
</motion.div>
```

## Project Structure

```
src/
├── app/                      
│   ├── page.tsx             # Main dashboard
│   ├── upload/              
│   │   └── page.tsx         # Upload dashboard
│   ├── settings/            
│   │   └── page.tsx         # Settings panel
│   ├── evaluation/          
│   │   └── page.tsx         # Evaluation dashboard
│   ├── layout.tsx           # Root layout
│   ├── providers.tsx        # React Query + Toaster
│   └── globals.css          # Global styles + themes
├── components/              
│   ├── common/              
│   │   ├── Button.tsx       
│   │   ├── Card.tsx         
│   │   ├── Input.tsx        
│   │   ├── Slider.tsx       
│   │   ├── Badge.tsx        
│   │   ├── Modal.tsx        
│   │   ├── Tooltip.tsx      
│   │   ├── LoadingSpinner.tsx
│   │   └── ErrorMessage.tsx 
│   ├── dashboard/           
│   │   ├── QueryInput.tsx   
│   │   ├── ModelSelector.tsx
│   │   ├── ParameterControls.tsx
│   │   └── ResponseComparison.tsx
│   ├── upload/              
│   │   ├── DragDropZone.tsx 
│   │   ├── UploadProgress.tsx
│   │   └── FileList.tsx     
│   ├── settings/            
│   │   ├── ApiKeyManager.tsx
│   │   ├── DefaultParameters.tsx
│   │   ├── IndexManagement.tsx
│   │   └── ThemeSelector.tsx
│   ├── evaluation/          
│   │   ├── TestUploader.tsx 
│   │   └── MetricsDisplay.tsx
│   └── layout/              
│       └── Navigation.tsx   
├── lib/                     
│   ├── api.ts               # Axios API client
│   ├── models.ts            # Available models
│   ├── utils.ts             # Helper functions
│   ├── constants.ts         # App constants + colors
│   └── animations.ts        # Framer Motion variants
├── hooks/                   
│   ├── useTheme.ts          # Theme management
│   ├── useDebounce.ts       # Debounce hook
│   └── useLocalStorage.ts   # localStorage hook
├── stores/                  
│   └── queryStore.ts        # Zustand global state
└── types/                   
    └── index.ts             # TypeScript definitions
```

## Environment Variables

Create a `.env.local` file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## State Management (Zustand)

The app uses Zustand for lightweight, performant state management:

```typescript
import { useQueryStore } from '@/stores/queryStore';

const { 
  currentQuery, 
  selectedModels, 
  parameters,
  submitQuery,
  setQuery 
} = useQueryStore();
```

## API Integration (TanStack Query)

React Query handles all API requests with caching and error handling:

```typescript
import { useQuery, useMutation } from '@tanstack/react-query';

const { data, isLoading } = useQuery({
  queryKey: ['documents'],
  queryFn: uploadAPI.getDocuments,
});

const mutation = useMutation({
  mutationFn: uploadAPI.uploadDocument,
  onSuccess: () => toast.success('Uploaded!'),
});
```

## Custom Hooks

- `useTheme()` - Light/dark mode management with localStorage persistence
- `useDebounce()` - Debounce values (e.g., search inputs)
- `useLocalStorage()` - Sync state with localStorage

## Features in Detail

### Upload Dashboard
- **DragDropZone**: 400px height, file validation, 100MB max size
- **UploadProgress**: Animated progress bars with status badges
- **FileList**: Searchable table with sorting, pagination, and batch actions

### Settings Panel
- **ApiKeyManager**: Secure API key storage with encryption indicators
- **DefaultParameters**: Save default query parameters
- **IndexManagement**: Vector index metrics and management tools
- **ThemeSelector**: Toggle between light and dark modes

### Evaluation Dashboard
- **TestUploader**: CSV upload for test queries with preview
- **MetricsDisplay**: Performance charts with F1 Score, latency metrics

## License

MIT
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── page.tsx           # Dashboard (Main query interface)
│   │   ├── upload/            # Document upload page
│   │   ├── settings/          # System configuration
│   │   ├── evaluation/        # Performance testing
│   │   ├── layout.tsx         # Root layout
│   │   ├── providers.tsx      # React Query & Toast provider
│   │   └── globals.css        # Global styles
│   ├── components/
│   │   ├── common/            # Reusable UI components
│   │   │   ├── Button.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Input.tsx
│   │   │   └── Slider.tsx
│   │   ├── dashboard/         # Dashboard-specific components
│   │   │   ├── QueryInput.tsx
│   │   │   ├── ModelSelector.tsx
│   │   │   ├── ParameterControls.tsx
│   │   │   └── ResponseComparison.tsx
│   │   └── layout/            # Layout components
│   │       └── Navigation.tsx
│   ├── stores/                # Zustand state management
│   │   └── queryStore.ts
│   ├── lib/                   # Utilities and API clients
│   │   ├── api.ts            # Axios API client
│   │   ├── models.ts         # Model configurations
│   │   └── utils.ts          # Helper functions
│   └── types/                 # TypeScript type definitions
│       └── index.ts
├── public/                    # Static assets
├── package.json
├── tsconfig.json
├── tailwind.config.js
└── next.config.js
```

## 🎨 Page Overview

### 1. Dashboard (`/`)
**Main query interface with parallel LLM execution**

Features:
- Large, prominent query input with autocomplete
- Multi-select model chooser (max 5 models)
- Real-time parameter controls (temperature, top-p, etc.)
- Response comparison grid with multiple view modes
- Retrieved context chunks with relevance scores
- Feedback buttons and copy functionality

### 2. Upload (`/upload`)
**Multimodal document ingestion**

Features:
- Drag-and-drop file upload
- URL fetch capability
- Direct text input
- Upload progress tracking
- Document management (view, delete)
- Support for multiple file types

### 3. Settings (`/settings`)
**System configuration**

Features:
- API key management for all providers
- Default parameter configuration
- Vector index settings (chunk size, overlap)
- Index rebuild functionality

### 4. Evaluation (`/evaluation`)
**System testing and metrics**

Features:
- Test set upload (JSON)
- Multi-model evaluation
- Performance charts (latency, accuracy, relevance)
- Metrics comparison table

## 🚀 Getting Started

### Prerequisites
- Node.js 18+ 
- npm or yarn
- Backend API server running (default: http://localhost:8000)

### Installation

1. **Clone the repository**
```bash
cd parallel_RAG_deep
```

2. **Install dependencies**
```bash
npm install
```

3. **Configure environment variables**
Create a `.env.local` file:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. **Run the development server**
```bash
npm run dev
```

5. **Open your browser**
Navigate to [http://localhost:3000](http://localhost:3000)

### Build for Production

```bash
npm run build
npm start
```

## 🎯 Key Components

### QueryInput
Large search box with autocomplete from query history. Features character counter, keyboard shortcuts, and history dropdown.

### ModelSelector
Multi-select interface for choosing models with visual cards, provider badges, and animated selection feedback.

### ParameterControls
Fine-tune query parameters with custom sliders, tooltips, and reset functionality.

### ResponseComparison
Compare responses from multiple models with three view modes, Markdown rendering, and feedback buttons.

## 🔧 API Integration

The frontend expects the following backend endpoints:

### Query API
- `POST /api/query` - Execute query across models
- `GET /api/query/history` - Get query history

### Upload API
- `POST /api/upload` - Upload document
- `GET /api/upload/documents` - List documents
- `DELETE /api/upload/documents/:id` - Delete document

### Settings API
- `GET /api/settings` - Get system settings
- `PUT /api/settings` - Update settings
- `POST /api/settings/validate-key` - Validate API key
- `POST /api/settings/rebuild-index` - Rebuild vector index

### Evaluation API
- `POST /api/evaluation/test-set` - Upload test set
- `POST /api/evaluation/run` - Run evaluation
- `GET /api/evaluation/metrics` - Get metrics

## 📱 Responsive Design

Fully responsive with mobile, tablet, and desktop breakpoints. Features collapsible sidebar, stacked layout for small screens, and touch-optimized interactions.

## 🚀 Performance Optimizations

- Code Splitting with Next.js App Router
- API Caching with React Query
- Lazy Loading components
- Memoization for expensive renders

## 📄 License

MIT License - feel free to use this project for your own RAG implementations!

---

**Built with ❤️ for the RAG community**
