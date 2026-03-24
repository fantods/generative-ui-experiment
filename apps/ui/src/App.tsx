import { CopilotKit } from "@copilotkit/react-core";
import { useAgentContext, CopilotChat } from "@copilotkit/react-core/v2";
import { useChatKit } from "@/components/chat-kit";
import { s } from "@hashbrownai/core";
import { chatTheme } from "@/lib/chat-theme";
import { useInitialSuggestions } from "@/lib/suggestions";

export function App() {
  return (
    <CopilotKit
      runtimeUrl={
        import.meta.env.VITE_RUNTIME_URL
          ? `${import.meta.env.VITE_RUNTIME_URL}/api/copilotkit`
          : "/api/copilotkit"
      }
      showDevConsole={false}
    >
      <Page />
    </CopilotKit>
  );
}

export function Page() {
  const chatKit = useChatKit();
  useAgentContext({
    description: "output_schema",
    value: s.toJsonSchema(chatKit.schema),
  });
  useInitialSuggestions();

  return <Chat />;
}

function Chat() {
  return (
    <main className="flex flex-col h-dvh w-full bg-gradient-to-b from-zinc-50 to-zinc-100 dark:from-zinc-950 dark:to-zinc-900">
      <div className="flex-1 overflow-y-auto px-4 py-6 sm:px-6 lg:px-8">
        <div className="max-w-3xl mx-auto">
          <CopilotChat {...chatTheme} />
        </div>
      </div>
    </main>
  );
}
