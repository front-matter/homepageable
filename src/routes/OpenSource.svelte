<script>
  import Header from '../lib/components/Header.svelte'
  import Footer from '../lib/components/Footer.svelte'
</script>

<Header />
<div class="bg-white">
  <div class="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8 lg:py-24">
    <div class="mx-auto max-w-3xl text-center">
      <h2 class="text-3xl font-extrabold text-green-600">Open source software</h2>
      <p class="mt-4 text-lg text-gray-500">
        Front Matter is built with open source software, including the following key components:
      </p>
    </div>
    <dl class="mt-12 space-y-10 sm:grid sm:grid-cols-2 sm:gap-x-6 sm:gap-y-12 sm:space-y-0 lg:grid-cols-4 lg:gap-x-8">
      <div class="relative">
        <dt><a href="https://github.com/inveniosoftware/invenio-app-rdm" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">InvenioRDM</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">The turn-key research data management platform built on Invenio.<p class="mt-2 text-sm font-sans">Original author Lars Holm Nielsen</p></dd>
      </div>
      <div class="relative">
        <dt><a href="https://github.com/TryGhost/Ghost" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">Ghost</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">Ghost is a blogging platform, designed to simplify the process of online publishing.<p class="mt-2 text-sm font-sans">Original authors John O&apos;Nolan, Hannah Wolfe</p></dd>
      </div>
      <div class="relative">
        <dt><a href="https://github.com/vercel/next.js/" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">Next.js</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">A front-end development web framework that enables server-side rendering and generating static websites.<p class="mt-2 text-sm font-sans">Original author Guillermo Rauch</p></dd>
      </div>
      <div class="relative">
        <dt><a href="https://github.com/jgm/pandoc" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">Pandoc</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">The universal markup converter is a library for converting from one markup format to another.<p class="mt-2 text-sm font-sans">Original author John MacFarlane</p></dd>
      </div>
      <div class="relative">
        <dt><a href="https://github.com/citation-style-language/styles" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">CSL</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">Citation Style Language (CSL) automates the formatting of citations and bibliographies.<p class="mt-2 text-sm font-sans">Original authors Bruce D&apos;Arcus, Frank Bennett, Rintze Zelle</p></dd>
      </div>
      <div class="relative">
        <dt><a href="https://github.com/plausible/hosting" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">Plausible</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">Plausible provides all website traffic metrics at a glance in a simple and modern web analytics dashboard.<p class="mt-2 text-sm font-sans">Original authors Marko Saric, Uku Täht</p></dd>
      </div>
    </dl>
    <div class="mx-auto max-w-3xl text-center">
      <p class="mt-4 text-lg text-gray-500">Front Matter has released the following open source software:</p>
    </div>
    <dl class="mt-12 space-y-10 sm:grid sm:grid-cols-2 sm:gap-x-6 sm:gap-y-12 sm:space-y-0 lg:grid-cols-4 lg:gap-x-8">
      <div class="relative">
        <dt><a href="https://github.com/front-matter/commonmeta" class="ml-9 border-b-0 text-xl font-bold font-sans text-green-600" target="_blank" rel="noopener noreferrer">Commonmeta</a></dt>
        <dd class="ml-9 mt-0 text-base text-gray-500">Go package and command-line utility for the conversion of scholarly metadata into different metadata formats, including Crossref, DataCite, and schema.org.<p class="mt-2 text-sm font-sans">Original author Martin Fenner</p></dd>
      </div>
    </dl>
  </div>
</div>
<Footer />
