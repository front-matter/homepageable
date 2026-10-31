<script>
  import './app.css'
  import Home from './routes/Home.svelte'
  import Team from './routes/Team.svelte'
  import MartinFenner from './routes/MartinFenner.svelte'
  import OpenSource from './routes/OpenSource.svelte'
  import PrivacyPolicy from './routes/PrivacyPolicy.svelte'
  import NotFound from './routes/NotFound.svelte'

  const path = window.location.pathname

  let page = Home

  if (path === '/team') {
    page = Team
  } else if (path === '/mfenner') {
    page = MartinFenner
  } else if (path === '/open-source') {
    page = OpenSource
  } else if (path === '/privacy-policy') {
    page = PrivacyPolicy
  } else if (path !== '/') {
    page = NotFound
  }
</script>

<svelte:head>
  <title>Front Matter</title>
</svelte:head>

<svelte:component this={page} />
