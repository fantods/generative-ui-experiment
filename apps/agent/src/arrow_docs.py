"""
Arrow.js documentation for agent context.
"""

ARROW_DOCS = """
# Arrow.js Core API Reference

Arrow.js is a tiny, reactive UI runtime built around JavaScript modules, template literals, and the DOM.

## Package Imports

```typescript
import { html, reactive, watch, component, pick, props } from '@arrow-js/core'
import type { ArrowTemplate, Props, Reactive } from '@arrow-js/core'
```

## Core API

### `html` — Tagged Template Literal

Creates an ArrowTemplate — a function that mounts DOM to a parent node.

```typescript
import { html } from '@arrow-js/core'

// Static template
const greeting = html`<h1>Hello, world</h1>`

// Mount to DOM:
greeting(document.getElementById('app'))

// Or get a DocumentFragment:
const fragment = greeting()
```

**Expression Types:**

- **Static** (render once): any non-function value
  ```typescript
  html`<p>${someString}</p>`
  ```
- **Reactive** (live updates): wrap in an arrow function
  ```typescript
  html`<p>${() => data.count}</p>`
  ```
- **Templates/components**: nest directly
  ```typescript
  html`<div>${otherTemplate}</div>`
  html`<div>${MyComponent({ label: 'hi' })}</div>`
  ```
- **Lists**: return an array of templates
  ```typescript
  html`<ul>${() => items.map(i => html`<li>${i.name}</li>`)}</ul>`
  ```
- **Events**: `@eventName` attribute
  ```typescript
  html`<button @click="${(e) => handleClick(e)}">Click</button>`
  ```
- **Attributes**: static or reactive
  ```typescript
  html`<div class="${staticClass}"></div>`
  html`<div class="${() => data.active ? 'on' : 'off'}"></div>`
  ```
- **IDL properties**: prefix with `.`
  ```typescript
  html`<input .value="${() => data.text}" />`
  ```

**Key rule**: expressions are *static by default*. Only function expressions (`() => ...`) create reactive bindings.

### `reactive` — Observable State

```typescript
import { reactive } from '@arrow-js/core'

// Plain object → reactive proxy
const data = reactive({ count: 0, items: [] })

data.count++               // triggers observers
data.items.push('hello')   // array mutations trigger parent observers

// Computed value
const totals = reactive({
  total: reactive(() => data.count * 10)
})
totals.total  // reads like a normal value, auto-updates
```

**Rules:**
- Only objects and arrays can be reactive. Primitives cannot.
- Nested objects are lazily made reactive on first access.
- `reactive()` on an already-reactive object returns the same proxy.

### `watch` — Side Effects

```typescript
import { reactive, watch } from '@arrow-js/core'

const data = reactive({ price: 25, quantity: 10 })

// Single-effect form
watch(() => {
  console.log(`Total: ${data.price * data.quantity}`)
})

// Getter + effect form
watch(
  () => data.price * data.quantity,
  (total) => console.log(`Total: ${total}`)
)
```

**Rules:**
- Dependencies are auto-discovered from reactive reads inside the watcher.
- Returns `[returnValue, stop]` — call `stop()` to unsubscribe.

### `component` — Stable Component Instances

Components wrap a factory function to provide stable local state across parent re-renders.

```typescript
import { component, html, reactive } from '@arrow-js/core'
import type { Props } from '@arrow-js/core'

const Counter = component((props: Props<{ count: number }>) => {
  // This factory runs ONCE per render slot.
  // Local state survives parent re-renders.
  const local = reactive({ clicks: 0 })

  return html`<button @click="${() => local.clicks++}">
    Root count ${() => props.count} | Local clicks ${() => local.clicks}
  </button>`
})

// Use in a template:
const state = reactive({ count: 1 })
html`${Counter(state)}`
```

**Critical rules:**

1. The factory function runs **once per slot**, not on every update.
2. **Never destructure props** at the top of the factory — read them lazily:
   ```typescript
   // WRONG — captures value once, never updates:
   const Counter = component(({ count }) => {
     return html`<p>${count}</p>`
   })

   // RIGHT — reads lazily, stays reactive:
   const Counter = component((props) => {
     return html`<p>${() => props.count}</p>`
   })
   ```
3. Use `pick(source, ...keys)` to narrow a large reactive object:
   ```typescript
   import { pick } from '@arrow-js/core'
   const state = reactive({ count: 1, theme: 'dark', locale: 'en' })
   html`${Counter(pick(state, 'count'))}`
   ```
4. Use `.key()` when rendering components in keyed lists:
   ```typescript
   html`${() => items.map(item => ItemCard(item).key(item.id))}`
   ```
5. Factory must return an `ArrowTemplate` (the result of `html\`...\``).

## Template Patterns

### Tailwind CSS in Templates

```typescript
html`<div class="flex items-center gap-4 px-6 py-3 bg-white">
  <span class="text-sm font-medium">${() => props.label}</span>
</div>`
```

### Conditional Rendering

```typescript
// Reactive conditional
html`${() => data.isOpen ? html`<div class="dropdown">...</div>` : ''}`

// Static conditional
html`${isDocsPage ? Navigation() : ''}`
```

### List Rendering

```typescript
html`<ul>
  ${() => data.items.map(item =>
    html`<li>${item.name}</li>`.key(item.id)
  )}
</ul>`
```

### Nesting Components

```typescript
html`
  <div>
    ${Header()}
    <main>${content}</main>
    ${Footer()}
  </div>
`
```

## Common Mistakes to Avoid

1. **Forgetting the function wrapper for reactive expressions:**
   ```typescript
   // Bug — renders once, never updates:
   html`<p>${data.count}</p>`
   // Fix:
   html`<p>${() => data.count}</p>`
   ```

2. **Destructuring component props:**
   ```typescript
   // Bug — captures values once:
   const Foo = component(({ x, y }) => html`<p>${x}, ${y}</p>`)
   // Fix — read props lazily:
   const Foo = component((props) => html`<p>${() => props.x}, ${() => props.y}</p>`)
   ```

3. **Not calling `.key()` on list-rendered components:**
   Without keys, list patches reuse slots by position. If items reorder, local component state will attach to the wrong item.

4. **Using `component()` when a plain function suffices:**
   Static content sections don't need component wrappers. Only use `component()` when local state or stable instance identity matters.
"""
