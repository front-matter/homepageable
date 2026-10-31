// Fetches external data and writes it to src/lib as JSON. Runs as part of
// `pnpm build`.
import { existsSync, writeFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

import { Cite } from '@citation-js/core'
import '@citation-js/plugin-csl'

const publicationsUrl = 'https://api.zotero.org/users/13755/publications/items/top?format=json&include=csljson&tag=Featured'
const profileUrl = 'https://commonmeta.org/api/handles/0000-0003-1419-2405'

async function fetchJson(url, headers) {
  const response = await fetch(url, { headers })
  if (!response.ok) throw new Error(`${url} returned ${response.status}`)
  return response.json()
}

// Some records store family names in all caps, e.g. "HAAK".
const fixCase = (author) =>
  author.family && author.family === author.family.toUpperCase()
    ? { ...author, family: author.family.charAt(0) + author.family.slice(1).toLowerCase() }
    : author

const linkDoi = (html) =>
  html.replace(/https:\/\/doi\.org\/[^\s<]+/g, (url) => `<a href="${url}" class="border-b-0 text-green-600 hover:text-green-500">${url}</a>`)

async function loadPublications() {
  const items = await fetchJson(publicationsUrl)

  return items
    .sort((a, b) => b.meta.parsedDate.localeCompare(a.meta.parsedDate))
    .map(({ key, csljson }) => ({
      key,
      html: linkDoi(
        new Cite({ ...csljson, author: csljson.author?.map(fixCase) }).format('bibliography', {
          format: 'html',
          template: 'apa',
          lang: 'en-US'
        })
      )
    }))
}

// The description is plain text, but PersonCard renders the bio as HTML.
const toHtml = (text) => text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/\n/g, '<br />')

async function loadProfile() {
  const { description } = await fetchJson(profileUrl, { Accept: 'application/vnd.commonmeta+json' })
  if (!description) throw new Error(`${profileUrl} has no description`)

  return { description: toHtml(description) }
}

async function update(name, load) {
  const outputPath = fileURLToPath(new URL(`../src/lib/${name}.json`, import.meta.url))
  try {
    writeFileSync(outputPath, `${JSON.stringify(await load(), null, 2)}\n`)
    console.log(`Updated ${name}`)
  } catch (error) {
    // An outage shouldn't block a release, so fall back to the committed file.
    if (!existsSync(outputPath)) throw error
    console.warn(`Keeping existing ${name}, update failed: ${error.message}`)
  }
}

await update('publications', loadPublications)
await update('profile', loadProfile)
