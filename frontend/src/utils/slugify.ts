/**
 * Deterministic project code generator.
 * Produces a lowercase slug from a project name, following RFC 3986 conventions.
 * e.g. "My Project Name" -> "my-project-name"
 * e.g. "CLI Verify 2.0" -> "cli-verify-2-0"
 */
export const slugify = (name: string): string => {
  if (!name || name.trim() === '') {
    return ''
  }

  // Normalize Unicode to ASCII (remove diacritics, etc.)
  const asciiName = name
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')

  // Lowercase, replace non-alphanumeric chars with hyphens
  let slug = asciiName
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')

  // Collapse multiple consecutive hyphens into one
  slug = slug.replace(/-{2,}/g, '-')

  return slug
}