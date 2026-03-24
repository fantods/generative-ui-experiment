import { CopilotChatProps } from "@copilotkit/react-core/v2";

export const chatTheme: CopilotChatProps = {
  messageView: {
    className:
      "bg-transparent [&::-webkit-scrollbar]:hidden [-ms-overflow-style:'none'] [scrollbar-width:'none'] space-y-6",
    userMessage: {
      className: "flex justify-end",
      messageRenderer: "text-blue-500",
    },
    assistantMessage: {
      className: "bg-transparent",
    },
  },
  className: "bg-transparent h-full flex flex-col",
  input: {
    className: "border-t border-zinc-200/80 dark:border-zinc-800 bg-white/80 dark:bg-zinc-900/80 backdrop-blur-sm p-4",
    containerClassName: "max-w-3xl mx-auto",
    textArea: {
      className: "w-full rounded-2xl bg-zinc-100 dark:bg-zinc-800 px-5 py-3.5 text-zinc-900 dark:text-zinc-100 placeholder-zinc-400 dark:placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-violet-500/50 transition-all text-[15px] resize-none",
      placeholder: "Describe the UI you want to create...",
    },
    sendButton: {
      className: "absolute right-2 bottom-2 w-10 h-10 rounded-xl bg-gradient-to-br from-violet-500 to-purple-600 text-white flex items-center justify-center hover:from-violet-600 hover:to-purple-700 transition-all shadow-md shadow-violet-500/25 hover:shadow-lg hover:shadow-violet-500/30",
    },
  },
  suggestionView: {
    className: "bg-transparent",
  },
};
