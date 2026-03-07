<script lang="ts">
	import { onMount } from 'svelte';
	import XPost from './XPost.svelte';

	type Post = {
		author?: { name?: string; username?: string };
		content?: string;
		image?: string;
		timestamp?: string;
		stats?: { replies?: number; retweets?: number; likes?: number };
	};

	let posts = $state<Array<Post>>([]);
	let loading = $state(true);
	let error = $state<string | null>(null);
	let bottomObserver = $state<Element | null>(null);
	let observer: IntersectionObserver | null = null;

	async function fetchPost() {
		loading = true;
		error = null;
		try {
			const res = await fetch('http://localhost:5888/gen');
			if (!res.ok) throw new Error('Failed to fetch');
			posts.push((await res.json()) as Post);
		} catch (e) {
			error = e instanceof Error ? e.message : 'Unknown error';
		} finally {
			loading = false;
		}
	}

	onMount(() => {
		fetchPost();
		fetchPost();
		fetchPost();
		fetchPost();

		observer = new IntersectionObserver(
			(entries) => {
				if (entries[0].isIntersecting && !loading) {
					fetchPost();
				}
			},
			{ threshold: 0.1 }
		);

		return () => {
			observer?.disconnect();
		};
	});

	$effect(() => {
		if (bottomObserver && observer) {
			observer.observe(bottomObserver);
		}
	});
</script>

<div class="min-h-screen bg-black p-4 text-white">
	<div class="mx-auto max-w-xl">
		<div class="mb-4 flex items-center justify-between">
			<h1 class="text-xl font-bold">Feed</h1>
			<button
				onclick={fetchPost}
				class="rounded-full bg-sky-500 px-4 py-2 text-sm font-semibold transition-colors hover:bg-sky-600"
			>
				Generate New Post </button>
		</div>

		{#if loading && posts.length === 0}
			<div class="flex items-center justify-center py-12">
				<div class="h-8 w-8 animate-spin rounded-full border-b-2 border-sky-500"></div>
			</div>
		{:else if error}
			<div class="rounded-lg border border-red-500 bg-red-900/30 p-4 text-red-400">
				Error: {error}
			</div>
		{:else if posts.length > 0}
			{#each posts as post, index (index)}
				<XPost {post} />
			{/each}
			{#if loading}
				<div class="flex items-center justify-center py-12">
					<div class="h-8 w-8 animate-spin rounded-full border-b-2 border-sky-500"></div>
				</div>
			{/if}
		{/if}

		<div bind:this={bottomObserver} class="h-1"></div>
	</div>
</div>
