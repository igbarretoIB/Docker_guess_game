// Testes de renderização da aplicação raiz e dos links de navegação.
// React Testing Library consulta a interface como um usuário faria,
// procurando elementos pelo texto apresentado na tela.
import { render, screen } from '@testing-library/react';
import App from './App';
import React from 'react';

// Verifica que o link Home está presente após renderizar a aplicação.
test('renders home link', () => {
  render(
    <App />
  );
  const homeLink = screen.getByText(/Home/i);
  expect(homeLink).toBeInTheDocument();
});

// Verifica que o link Maker direciona visualmente para a área de criação.
test('renders maker link', () => {
  render(
    <App />
  );
  const makerLink = screen.getByText(/Maker/i);
  expect(makerLink).toBeInTheDocument();
});

// Verifica que o link Breaker está presente no menu principal.
test('renders breaker link', () => {
  render(
    <App />
  );
  const breakerLink = screen.getByText(/Breaker/i);
  expect(breakerLink).toBeInTheDocument();
});
