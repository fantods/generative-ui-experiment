import { s } from "@hashbrownai/core";
import { exposeComponent, exposeMarkdown, useUiKit } from "@hashbrownai/react";

function Fallback() {
  return <div className="animate-pulse text-zinc-400">Loading...</div>;
}

export function useChatKit() {
  return useUiKit({
    components: [
      exposeMarkdown(),
      exposeComponent(
        ({ children }) => (
          <div className="rounded-xl border border-zinc-200 dark:border-zinc-700 bg-white dark:bg-zinc-800 p-4 shadow-sm">
            {children}
          </div>
        ),
        {
          name: "card",
          description: "A card container for grouping content.",
          fallback: () => <Fallback />,
          children: "any",
        }
      ),
      exposeComponent(
        ({ children, gap, direction }) => (
          <div
            className={`flex ${direction === "column" ? "flex-col" : "flex-row"} ${gap ? `gap-${gap}` : ""}`}
          >
            {children}
          </div>
        ),
        {
          name: "stack",
          description: "A flex container for laying out children horizontally or vertically.",
          fallback: () => <Fallback />,
          props: {
            gap: s.string("Gap size: '1', '2', '4', '6', '8'"),
            direction: s.enumeration("Direction", ["row", "column"]),
          },
          children: "any",
        }
      ),
      exposeComponent(
        ({ children, level }) => {
          const Tag = (level || "h2") as keyof JSX.IntrinsicElements;
          return <Tag className="text-xl font-semibold text-zinc-900 dark:text-zinc-100">{children}</Tag>;
        },
        {
          name: "heading",
          description: "A heading element for titles.",
          fallback: () => <Fallback />,
          props: {
            level: s.enumeration("Heading level", ["h1", "h2", "h3", "h4"]),
          },
          children: "text",
        }
      ),
      exposeComponent(
        ({ children }) => (
          <p className="text-zinc-600 dark:text-zinc-300 leading-relaxed">{children}</p>
        ),
        {
          name: "text",
          description: "A paragraph of text.",
          fallback: () => <Fallback />,
          children: "text",
        }
      ),
      exposeComponent(
        ({ children, variant }) => {
          const variantClass =
            variant === "primary"
              ? "bg-violet-500 hover:bg-violet-600 text-white"
              : variant === "secondary"
                ? "bg-zinc-200 dark:bg-zinc-700 hover:bg-zinc-300 dark:hover:bg-zinc-600 text-zinc-900 dark:text-zinc-100"
                : "border border-zinc-300 dark:border-zinc-600 hover:bg-zinc-100 dark:hover:bg-zinc-800 text-zinc-900 dark:text-zinc-100";
          return (
            <button className={`px-4 py-2 rounded-lg font-medium transition-colors ${variantClass}`}>
              {children}
            </button>
          );
        },
        {
          name: "button",
          description: "A clickable button.",
          fallback: () => <Fallback />,
          props: {
            variant: s.enumeration("Button style", ["primary", "secondary", "outline"]),
          },
          children: "text",
        }
      ),
      exposeComponent(
        ({ placeholder, type }) => (
          <input
            type={type || "text"}
            placeholder={placeholder}
            className="w-full px-4 py-2 rounded-lg border border-zinc-300 dark:border-zinc-600 bg-white dark:bg-zinc-800 text-zinc-900 dark:text-zinc-100 placeholder-zinc-400 focus:outline-none focus:ring-2 focus:ring-violet-500"
          />
        ),
        {
          name: "input",
          description: "A text input field.",
          fallback: () => <Fallback />,
          props: {
            placeholder: s.string("Placeholder text"),
            type: s.enumeration("Input type", ["text", "email", "password", "number"]),
          },
          children: false,
        }
      ),
      exposeComponent(
        ({ label, children }) => (
          <label className="block">
            <span className="block text-sm font-medium text-zinc-700 dark:text-zinc-300 mb-1">
              {label}
            </span>
            {children}
          </label>
        ),
        {
          name: "form_field",
          description: "A form field with a label and input child.",
          fallback: () => <Fallback />,
          props: {
            label: s.string("Field label"),
          },
          children: "any",
        }
      ),
      exposeComponent(
        ({ src, alt }) => (
          <div className="w-full h-48 rounded-lg bg-zinc-100 dark:bg-zinc-800 flex items-center justify-center text-zinc-400">
            {alt || "Image placeholder"}
          </div>
        ),
        {
          name: "image",
          description: "An image placeholder.",
          fallback: () => <Fallback />,
          props: {
            src: s.string("Image URL"),
            alt: s.string("Alt text"),
          },
          children: false,
        }
      ),
      exposeComponent(
        ({ children }) => (
          <div className="w-full border-t border-zinc-200 dark:border-zinc-700 my-4" />
        ),
        {
          name: "divider",
          description: "A horizontal divider line.",
          fallback: () => <Fallback />,
          children: false,
        }
      ),
    ],
  });
}
