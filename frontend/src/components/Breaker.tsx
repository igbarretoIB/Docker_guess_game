import React, { useState, ChangeEvent, FormEvent } from 'react';

/** Tela para enviar palpites a uma partida já criada. */
const Breaker: React.FC = () => {
    // Identificador da partida que será enviado como parte do caminho da API.
    const [gameId, setGameId] = useState<string>('');
    // Palpite digitado pelo jogador.
    const [guess, setGuess] = useState<string>('');
    // Texto de resultado retornado pelo backend.
    const [result, setResult] = useState<string>('');
    // Mensagem de erro apresentada quando a chamada falha.
    const [error, setError] = useState<string>('');

    /** Envia o palpite ao endpoint /guess/:game_id. */
    const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        try {
            const backendUrl = process.env.REACT_APP_BACKEND_URL; // Use the environment variable
            // A API recebe o game_id na URL e o palpite em um corpo JSON.
            const response = await fetch(`${backendUrl}/guess/${gameId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ guess }),
            });

            // O backend usa HTTP 404 quando o identificador não existe.
            if (response.status === 404) {
                throw new Error('Game not found');
            }

            // A propriedade result contém a mensagem produzida pela lógica do jogo.
            const data = await response.json();
            setResult(`Result: ${data.result}`);
            setError('');
        } catch (error) {
            console.error('Error submitting guess:', error);
            // setResult('');
            setError('Game not found');
        }
    };

    /** Atualiza o game_id conforme o usuário digita. */
    const handleGameIdChange = (event: ChangeEvent<HTMLInputElement>) => {
        setGameId(event.target.value);
    };

    /** Atualiza o palpite conforme o usuário digita. */
    const handleGuessChange = (event: ChangeEvent<HTMLInputElement>) => {
        setGuess(event.target.value);
    };

    return (
        <div>
            <h1>Guess the Word</h1>
            <form onSubmit={handleSubmit}>
                <label>
                    Game ID:
                    <input type="text" value={gameId} onChange={handleGameIdChange} />
                </label>
                <label>
                    Your Guess:
                    <input type="text" value={guess} onChange={handleGuessChange} />
                </label>
                <button type="submit">Submit Guess</button>
            </form>
            {error && <p className="error">{error}</p>}
            {result && <p className={result.startsWith('Result: Incorrect') ? 'incorrect' : ''}>{result}</p>}
        </div>
    );
};

export default Breaker;
