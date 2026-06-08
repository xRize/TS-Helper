declare module 'katex' {
  interface KatexOptions {
    displayMode?: boolean;
    throwOnError?: boolean;
    trust?: boolean;
    strict?: boolean | string | Function;
    macros?: Record<string, string>;
  }
  function renderToString(latex: string, options?: KatexOptions): string;
  export default { renderToString };
}
