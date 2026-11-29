
import React from 'react';
import './App.css';
import { BrowserRouter as Router, Route, Link, Routes } from 'react-router-dom';
import Maker from './components/Maker';
import Breaker from './components/Breaker';
import Home from './components/Home';

/**
 * Componente raiz da aplicação Guess Game.
 *
 * Configura o sistema de navegação utilizando React Router,
 * disponibilizando as páginas Home, Maker e Breaker.
 *
 * A aplicação utiliza BrowserRouter para sincronizar as rotas
 * com a URL do navegador.
 *
 * Returns:
 *     JSX.Element: Elemento React que representa a aplicação completa.
 *
 * Routes:
 *     /: Página inicial (Home).
 *     /maker: Página de criação de desafios (Maker).
 *     /breaker: Página de resolução de desafios (Breaker).
 */
function App(): JSX.Element {
  return (
    <Router>
      <div>
        {/* Menu de navegação compartilhado entre as páginas. */}
        <nav>
          <ul>
            <li>
              <Link to="/">Home</Link>
            </li>
            <li>
              <Link to="/maker">Maker</Link>
            </li>
            <li>
              <Link to="/breaker">Breaker</Link>
            </li>
          </ul>
        </nav>

        {/* 
          Routes identifica a rota atual e renderiza
          o componente correspondente.
        */}
        <Routes>
          <Route path="/maker" element={<Maker />} />
          <Route path="/breaker" element={<Breaker />} />
          <Route path="/" element={<Home />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
