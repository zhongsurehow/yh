document.addEventListener('DOMContentLoaded', () => {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const cardGrid = document.getElementById('codex-grid');
    const cards = Array.from(cardGrid.getElementsByClassName('card-codex-entry'));

    filterButtons.forEach(button => {
        button.addEventListener('click', () => {
            const filter = button.dataset.filter;

            cards.forEach(card => {
                const cardType = card.dataset.type;
                const cardElement = card.dataset.element;

                if (filter === 'all') {
                    card.style.display = 'block';
                } else if (filter === 'hexagram') {
                    if (cardType === 'hexagram') {
                        card.style.display = 'block';
                    } else {
                        card.style.display = 'none';
                    }
                } else if (filter === 'yang' || filter === 'yin') {
                    if (cardElement === filter) {
                        card.style.display = 'block';
                    } else {
                        card.style.display = 'none';
                    }
                }
            });
        });
    });
});
