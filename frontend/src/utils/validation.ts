export const isValidFileName = (fileName: string): boolean => {
  // Basic validation: not empty, no path separators
  return fileName.trim().length > 0 && !fileName.includes('/') && !fileName.includes('\');
};

export const encodeHTML = (str: string): string => {
  const div = document.createElement('div');
  div.appendChild(document.createTextNode(str));
  return div.innerHTML;
};

export const sanitizeInput = (input: string): string => {
  // Example: remove script tags, etc.
  return input.replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, '');
};
