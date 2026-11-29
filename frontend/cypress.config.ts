// Configuração TypeScript do Cypress para testes end-to-end.
// setupNodeEvents permite registrar tarefas e eventos no processo Node.
import { defineConfig } from "cypress";

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      // implement node event listeners here
    },
  },
});
