import React, { useState, ChangeEvent, FormEvent } from 'react';

/** Formulário de criação de uma nova partida. */
const Maker: React.FC = () => {
    // Estado controlado: guarda o valor digitado no campo Password.
    const [password, setPassword] = useState<string>('');
    // Armazena o identificador devolvido pelo endpoint POST /create.
    const [gameId, setGameId] = useState<string>('');

    /** Interrompe o submit padrão e envia a senha à API Flask. */
    const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        
        // Criando um AbortController
        // AbortController permite cancelar a requisição se o tempo limite vencer.
        const controller = new AbortController();
        const signal = controller.signal;

        // Definindo um timeout para a requisição
        // Cancela a requisição após cinco segundos, evitando espera indefinida.
        const timeoutId = setTimeout(() => controller.abort(), 5000); // Timeout de 5000ms (5 segundos)

        try {
            const backendUrl = process.env.REACT_APP_BACKEND_URL; // Use the environment variable
            // POST /create espera um corpo JSON com a propriedade password.
            const response = await fetch(`${backendUrl}/create`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ password }),
                signal: signal, // Passando o sinal para a requisição fetch
            });

            clearTimeout(timeoutId); // Cancela o timeout se a requisição for bem sucedida antes do tempo

            // Converte o corpo JSON e guarda o game_id para exibi-lo na tela.
            const data = await response.json();
            setGameId(data.game_id);
        } catch (error) {
    // Verificando se error é uma instância de Error
    if (error instanceof Error) {
        console.error('Error creating game:', error.message);

        // Agora podemos verificar com segurança a propriedade name do error
        if (error.name === 'AbortError') {
            console.error('Fetch aborted due to timeout');
        }
    } else {
        // Caso o erro capturado não seja uma instância de Error,
        // você pode decidir como lidar com esse caso.
        console.error('An unexpected error occurred');
    }
        }
    };

    /** Sincroniza o campo de senha com o estado do componente. */
    const handlePasswordChange = (event: ChangeEvent<HTMLInputElement>) => {
        setPassword(event.target.value);
    };

    return (
        <div>
            <h1>Create a New Game</h1>
            <form onSubmit={handleSubmit}>
                <label>
                    Password:
                    <input name="passcode" type="text" value={password} onChange={handlePasswordChange} />
                </label>
                <button type="submit">Create Game</button>
            </form>
            {gameId && <p>Game ID: {gameId}</p>}
        </div>
    );
};

export default Maker;
