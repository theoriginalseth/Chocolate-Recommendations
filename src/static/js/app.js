// State management
let selectedFlavor = null;
const API_BASE = '/api';

// Initialize the application
document.addEventListener('DOMContentLoaded', async () => {
    await loadFlavors();
});

/**
 * Load all available flavors and populate the grid
 */
async function loadFlavors() {
    try {
        const response = await fetch(`${API_BASE}/flavors`);
        if (!response.ok) throw new Error('Failed to load flavors');
        
        const flavors = await response.json();
        const flavorGrid = document.getElementById('flavorGrid');
        flavorGrid.innerHTML = '';
        
        flavors.forEach(flavor => {
            const button = document.createElement('button');
            button.className = 'flavor-button';
            button.textContent = flavor.name;
            button.onclick = () => selectFlavor(flavor.id, flavor.name);
            flavorGrid.appendChild(button);
        });
    } catch (error) {
        console.error('Error loading flavors:', error);
        alert('Failed to load flavors. Please refresh the page.');
    }
}

/**
 * Handle flavor selection
 */
function selectFlavor(flavorId, flavorName) {
    selectedFlavor = flavorId;
    
    // Update button states
    document.querySelectorAll('.flavor-button').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Show options section
    document.getElementById('optionsSection').style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    
    // Scroll to options
    document.getElementById('optionsSection').scrollIntoView({ behavior: 'smooth' });
}

/**
 * Get recommendations based on selected options
 */
async function getRecommendation() {
    if (!selectedFlavor) {
        alert('Please select a flavor first');
        return;
    }

    const includeCigar = document.getElementById('includeCigar').checked;
    const includeAlcohol = document.getElementById('includeAlcohol').checked;

    if (!includeCigar && !includeAlcohol) {
        alert('Please select at least one recommendation type');
        return;
    }

    try {
        const requestData = {
            flavor: selectedFlavor,
            include_cigar: includeCigar,
            include_alcohol: includeAlcohol
        };

        const response = await fetch(`${API_BASE}/recommendation`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestData)
        });

        if (!response.ok) throw new Error('Failed to get recommendations');

        const data = await response.json();
        displayRecommendations(data, includeCigar, includeAlcohol);
    } catch (error) {
        console.error('Error getting recommendations:', error);
        alert('Failed to get recommendations. Please try again.');
    }
}

/**
 * Display recommendations
 */
function displayRecommendations(data, includeCigar, includeAlcohol) {
    // Update flavor header
    document.getElementById('flavorName').textContent = data.flavor;
    document.getElementById('flavorDescription').textContent = data.description;

    // Display cigar recommendations
    if (includeCigar && data.cigars && data.cigars.length > 0) {
        const cigarSection = document.getElementById('cigarRecommendations');
        const cigarList = document.getElementById('cigarList');
        cigarList.innerHTML = '';

        data.cigars.forEach(cigar => {
            const card = createRecommendationCard(cigar);
            cigarList.appendChild(card);
        });

        cigarSection.style.display = 'block';
    } else {
        document.getElementById('cigarRecommendations').style.display = 'none';
    }

    // Display alcohol recommendations
    if (includeAlcohol && data.alcohol && data.alcohol.length > 0) {
        const alcoholSection = document.getElementById('alcoholRecommendations');
        const alcoholList = document.getElementById('alcoholList');
        alcoholList.innerHTML = '';

        data.alcohol.forEach(spirit => {
            const card = createRecommendationCard(spirit);
            alcoholList.appendChild(card);
        });

        alcoholSection.style.display = 'block';
    } else {
        document.getElementById('alcoholRecommendations').style.display = 'none';
    }

    // Show results section
    document.getElementById('resultsSection').style.display = 'block';
    document.getElementById('optionsSection').style.display = 'none';

    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({ behavior: 'smooth' });
}

/**
 * Create a recommendation card element
 */
function createRecommendationCard(item) {
    const card = document.createElement('div');
    card.className = 'recommendation-card';

    const title = document.createElement('h4');
    title.textContent = item.name;

    const typeDiv = document.createElement('div');
    typeDiv.className = 'card-detail';
    typeDiv.innerHTML = `
        <span class="card-label">Type/Strength:</span>
        <span class="card-value">${item.type || item.strength || 'Standard'}</span>
    `;

    const notesDiv = document.createElement('div');
    notesDiv.className = 'card-detail';
    notesDiv.innerHTML = `
        <span class="card-label">Notes:</span>
        <span class="card-value">${item.notes}</span>
    `;

    card.appendChild(title);
    card.appendChild(typeDiv);
    card.appendChild(notesDiv);

    return card;
}

/**
 * Reset selection and return to flavor selection
 */
function resetSelection() {
    selectedFlavor = null;
    
    // Clear active states
    document.querySelectorAll('.flavor-button').forEach(btn => {
        btn.classList.remove('active');
    });

    // Hide results and options
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('optionsSection').style.display = 'none';

    // Reset checkboxes
    document.getElementById('includeCigar').checked = true;
    document.getElementById('includeAlcohol').checked = true;

    // Scroll to top
    document.querySelector('header').scrollIntoView({ behavior: 'smooth' });
}
