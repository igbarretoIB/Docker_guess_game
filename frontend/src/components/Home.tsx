import React from 'react';
import { Link } from 'react-router-dom';

/** Página inicial com atalhos para criar ou participar de uma partida. */
const Home: React.FC = () => {
    return (
        <div>
            <h1>Welcome to the Guess Word Game</h1>
            {/* Navegação interna: não recarrega o documento HTML. */}
            <Link to="/maker">Create a Game</Link>
            <br />
            {/* Abre a tela em que o jogador informa game_id e palpite. */}
            <Link to="/breaker">Join a Game</Link>
        </div>
    );
};

export default Home;
