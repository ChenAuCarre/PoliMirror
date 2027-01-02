# Frontend

The browser displays the [conversation](chatbot-architecture.md#conversation-flow) and the [political compass](../assets/political-compass.svg). The backend supplies the messages, profile and coordinates.

## User interface

[Vue 3 and TypeScript](https://vuejs.org/guide/typescript/overview.html) components use the Composition API with `<script setup lang="ts">`. Local state includes the draft reply and loading indicator. [Tailwind CSS](https://tailwindcss.com/docs/installation/using-vite) styles the interface and [Vite](https://vite.dev/guide/) builds the browser assets.

## API communication

The browser uses the Fetch API to start a session, submit replies and clear the conversation through the [HTTP API](api.md). If a request fails during inference, the interface offers [Retry](api.md#error-handling-and-retry) so the user can continue without retyping the reply.
