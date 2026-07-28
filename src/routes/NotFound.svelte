<script>
  import Header from '../lib/components/Header.svelte'
  import Footer from '../lib/components/Footer.svelte'
</script>

<Header />
<div class="flex min-h-screen items-center justify-center bg-white px-4">
  <div class="text-center">
    <p class="text-sm font-semibold uppercase tracking-wide text-red-500">404</p>
    <h1 class="mt-2 text-3xl font-extrabold text-gray-900">Page not found</h1>
    <p class="mt-4 text-lg text-gray-600">The requested page could not be found.</p>
  </div>
</div>
<Footer />
