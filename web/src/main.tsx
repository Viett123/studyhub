import { createRoot } from 'react-dom/client';
import '@fontsource-variable/inter';
import '@fontsource-variable/fraunces';
import '@fontsource-variable/jetbrains-mono';
import 'katex/dist/katex.min.css';
import './lib/mathtext';
import './lib/pen';
import './styles/tokens.css';
import './styles/legacy.css';
import './styles/palettes.css';
import './styles/app.css';
import './styles/coach.css';
import App from './App';

createRoot(document.getElementById('root')!).render(<App />);
