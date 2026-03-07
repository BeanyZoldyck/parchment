<script lang="ts">
	import { goto } from '$app/navigation';

	let topicInput = $state('');
	let topics = $state<string[]>([]);

	function handleKeydown(e: KeyboardEvent) {
		if (e.key === 'Enter' && topicInput.trim()) {
			topics = [...topics, topicInput.trim()];
			topicInput = '';
		}
    else if (e.key === 'Enter' && !topicInput.trim()) {
      submitTopics();
    }
	}

	function removeTopic(index: number) {
		topics = topics.filter((_, i) => i !== index);
	}

	async function submitTopics() {
		if (topics.length === 0) return;
		await fetch('http://localhost:5888/submit', {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify({ topics })
		});
		goto('/feed');
	}
</script>

<div class="flex min-h-screen items-center justify-center bg-black p-4 text-white">
	<div class="w-full max-w-md">
		<div class="mb-8 text-center">
			<h1 class="mb-2 text-3xl font-bold">Parchment</h1>
			<p class="text-gray-500">What are you interested in?</p>
		</div>

		<div class="mb-6">
			<input
				type="text"
				bind:value={topicInput}
				onkeydown={handleKeydown}
				placeholder="Type a topic and press Enter"
				class="focus;border-sky-500 w-full rounded-xl border border-gray-800 bg-gray-900 px-4 py-3 text-white placeholder-gray-500 focus:ring-1 focus:ring-sky-500 focus:outline-none"
			/>
		</div>

		{#if topics.length > 0}
			<div class="mb-6 flex flex-wrap gap-2">
				{#each topics as topic, i}
					<span
						class="flex items-center gap-2 rounded-full bg-sky-500/20 px-3 py-1 text-sm text-sky-400"
					>
						{topic}
						<button onclick={() => removeTopic(i)} class="hover:text-white">&times;</button>
					</span>
				{/each}
			</div>
		{/if}

		<button
			onclick={submitTopics}
			disabled={topics.length === 0}
			class="w-full rounded-full bg-sky-500 py-3 font-semibold text-white transition-colors hover:bg-sky-600 disabled:cursor-not-allowed disabled:opacity-50"
		>
			Continue to Feed
		</button>
	</div>
</div>
