<script lang="ts">
	type Post = {
		author?: { name?: string; username?: string };
		content?: string;
		image?: string;
		timestamp?: string;
		stats?: { replies?: number; retweets?: number; likes?: number };
	};

	let post = $state<Post | null>(null);
	let loading = $state(true);
	let error = $state<string | null>(null);

	async function fetchPost() {
		loading = true;
		error = null;
		try {
			const res = await fetch('http://localhost:5888/gen');
			if (!res.ok) throw new Error('Failed to fetch');
			post = (await res.json()) as {
				author?: { name?: string; username?: string };
				content?: string;
				image?: string;
				timestamp?: string;
				stats?: { replies?: number; retweets?: number; likes?: number };
			};
		} catch (e) {
			error = e instanceof Error ? e.message : 'Unknown error';
		} finally {
			loading = false;
		}
	}

	fetchPost();
</script>

<div class="min-h-screen bg-black p-4 text-white">
	<div class="mx-auto max-w-xl">
		<div class="mb-4 flex items-center justify-between">
			<h1 class="text-xl font-bold">Home</h1>
			<button
				onclick={fetchPost}
				class="rounded-full bg-sky-500 px-4 py-2 text-sm font-semibold transition-colors hover:bg-sky-600"
			>
				Generate New Post
			</button>
		</div>

		{#if loading}
			<div class="flex items-center justify-center py-12">
				<div class="h-8 w-8 animate-spin rounded-full border-b-2 border-sky-500"></div>
			</div>
		{:else if error}
			<div class="rounded-lg border border-red-500 bg-red-900/30 p-4 text-red-400">
				Error: {error}
			</div>
		{:else if post}
			<article
				class="cursor-pointer rounded-xl border border-gray-800 p-4 transition-colors hover:bg-gray-900/50"
			>
				<div class="flex gap-3">
					<div
						class="flex h-12 w-12 flex-shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-sky-400 to-purple-500 text-xl font-bold"
					>
						{post.author?.name?.[0]?.toUpperCase() || 'A'}
					</div>
					<div class="min-w-0 flex-1">
						<div class="flex items-center gap-2">
							<span class="truncate font-bold">{post.author?.name || 'Anonymous'}</span>
							<span class="truncate text-gray-500">@{post.author?.username || 'user'}</span>
							<span class="text-gray-500">·</span>
							<span class="text-sm text-gray-500">{post.timestamp || 'Just now'}</span>
						</div>
						<p class="mt-1 text-[15px] leading-normal whitespace-pre-wrap">{post.content}</p>
						{#if post.image}
							<div class="mt-3 overflow-hidden rounded-2xl border border-gray-800">
								<img src={post.image} alt="Post media" class="h-auto w-full" />
							</div>
						{/if}
						<div class="mt-3 flex items-center gap-12 text-sm text-gray-500">
							<button class="group flex items-center gap-2 transition-colors hover:text-sky-400">
								<div class="rounded-full p-2 group-hover:bg-sky-400/10">
									<svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
										<path
											stroke-linecap="round"
											stroke-linejoin="round"
											stroke-width="1.5"
											d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"
										/>
									</svg>
								</div>
								<span>{post.stats?.replies || 0}</span>
							</button>
							<button class="group flex items-center gap-2 transition-colors hover:text-green-400">
								<div class="rounded-full p-2 group-hover:bg-green-400/10">
									<svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
										<path
											stroke-linecap="round"
											stroke-linejoin="round"
											stroke-width="1.5"
											d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"
										/>
									</svg>
								</div>
								<span>{post.stats?.retweets || 0}</span>
							</button>
							<button class="group flex items-center gap-2 transition-colors hover:text-pink-500">
								<div class="rounded-full p-2 group-hover:bg-pink-500/10">
									<svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
										<path
											stroke-linecap="round"
											stroke-linejoin="round"
											stroke-width="1.5"
											d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"
										/>
									</svg>
								</div>
								<span>{post.stats?.likes || 0}</span>
							</button>
							<button
								aria-label="Share post"
								class="group flex items-center gap-2 transition-colors hover:text-sky-400"
							>
								<div class="rounded-full p-2 group-hover:bg-sky-400/10">
									<svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
										<path
											stroke-linecap="round"
											stroke-linejoin="round"
											stroke-width="1.5"
											d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"
										/>
									</svg>
								</div>
							</button>
						</div>
					</div>
				</div>
			</article>
		{/if}
	</div>
</div>
