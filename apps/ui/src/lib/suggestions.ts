import { useConfigureSuggestions } from "@copilotkit/react-core/v2";

export function useInitialSuggestions() {
  useConfigureSuggestions({
    suggestions: [
      {
        title: "Create a form",
        message: "Generate a contact form with name, email, and message fields.",
      },
      {
        title: "Build a dashboard",
        message: "Create a simple dashboard with a header and two columns.",
      },
      {
        title: "Design a card",
        message: "Make a product card with an image placeholder, title, and button.",
      },
    ],
    available: "before-first-message",
  });
}
