// --------------------------------
// ELEMENT REFERENCES
// --------------------------------

const imageInput = document.getElementById("imageInput");
const imageGallery = document.getElementById("imageGallery");
const fileName = document.getElementById("fileName");
const result = document.getElementById("result");
const loading = document.getElementById("loading");
const predictButton = document.getElementById("predictButton");
const dropZone = document.getElementById("dropZone");

const speciesSearch = document.getElementById("speciesSearch");
const speciesSelect = document.getElementById("speciesSelect");
const speciesDetails = document.getElementById("speciesDetails");
const speciesCount = document.getElementById("speciesCount");

let selectedFiles = [];

// --------------------------------
// BIRD SPECIES DATABASE
// --------------------------------

const birdSpecies = [
    {
        name: "Asian-Green-Bee-Eater",
        scientific: "Merops orientalis",
        description: "A colourful, slender bird with bright green plumage. It catches bees, wasps and other flying insects in the air.",
        habitat: "Open woodlands, grasslands, agricultural fields and areas with scattered trees.",
        lifespan: "Approximately 5–8 years"
    },
    {
        name: "Brown-Headed-Barbet",
        scientific: "Psilopogon zeylanicus",
        description: "A medium-sized green bird with a brown head and a stout bill. Its loud, repeated calls are commonly heard in wooded areas.",
        habitat: "Gardens, orchards, wooded areas and urban parks.",
        lifespan: "Approximately 8–12 years"
    },
    {
        name: "Cattle-Egret",
        scientific: "Bubulcus ibis",
        description: "A white heron-like bird often seen near grazing cattle. It feeds on insects disturbed by livestock and other animals.",
        habitat: "Grasslands, wetlands, agricultural fields and grazing areas.",
        lifespan: "Approximately 10–15 years"
    },
    {
        name: "Common-Kingfisher",
        scientific: "Alcedo atthis",
        description: "A small, brightly coloured bird with blue upperparts, orange underparts and a long pointed bill. It dives into water to catch small fish.",
        habitat: "Rivers, ponds, lakes, streams and other freshwater habitats.",
        lifespan: "Approximately 5–10 years"
    },
    {
        name: "Common-Myna",
        scientific: "Acridotheres tristis",
        description: "A brown bird with a black head, yellow eye patch and yellow legs. It is adaptable and commonly found around human settlements.",
        habitat: "Gardens, farmland, open woodland and urban areas.",
        lifespan: "Approximately 4–12 years"
    },
    {
        name: "Common-Rosefinch",
        scientific: "Carpodacus erythrinus",
        description: "A small finch. Adult males have a distinctive rosy-red head and breast, while females and young birds are mostly brownish.",
        habitat: "Shrublands, forest edges, gardens and open woodland.",
        lifespan: "Approximately 5–8 years"
    },
    {
        name: "Common-Tailorbird",
        scientific: "Orthotomus sutorius",
        description: "A tiny, active bird known for stitching leaves together to make its nest. It has a greenish back and a long, often upright tail.",
        habitat: "Gardens, scrubland, parks and areas with dense vegetation.",
        lifespan: "Approximately 3–6 years"
    },
    {
        name: "Coppersmith-Barbet",
        scientific: "Psilopogon haemacephalus",
        description: "A small green bird with a colourful red forehead and throat. Its repetitive call sounds similar to a coppersmith striking metal.",
        habitat: "Gardens, orchards, wooded areas and urban parks.",
        lifespan: "Approximately 8–12 years"
    },
    {
        name: "Forest-Wagtail",
        scientific: "Dendronanthus indicus",
        description: "A distinctive wagtail with yellow and black markings. Unlike many other wagtails, it often moves along branches and tree trunks.",
        habitat: "Forest interiors, wooded areas and shaded plantations.",
        lifespan: "Approximately 5–8 years"
    },
    {
        name: "Gray-Wagtail",
        scientific: "Motacilla cinerea",
        description: "A slender wagtail with grey upperparts, yellow underparts and a long tail that frequently moves up and down.",
        habitat: "Streams, rivers, rocky waterways and wetland edges.",
        lifespan: "Approximately 5–8 years"
    },
    {
        name: "Hoopoe",
        scientific: "Upupa epops",
        description: "A striking bird with a long curved bill, black-and-white wings and a distinctive fan-shaped crest.",
        habitat: "Open countryside, grasslands, gardens and agricultural fields.",
        lifespan: "Approximately 5–10 years"
    },
    {
        name: "House-Crow",
        scientific: "Corvus splendens",
        description: "A familiar crow with a black head, wings and tail, and a grey neck and breast. It is highly adaptable and intelligent.",
        habitat: "Cities, towns, villages, coastal areas and agricultural landscapes.",
        lifespan: "Approximately 7–15 years"
    },
    {
        name: "Indian-Grey-Hornbill",
        scientific: "Ocyceros birostris",
        description: "A greyish bird with a long curved bill and a small casque. It is often seen flying between trees in search of fruit.",
        habitat: "Open forests, gardens, wooded areas and urban parks.",
        lifespan: "Approximately 10–15 years"
    },
    {
        name: "Indian-Peacock",
        scientific: "Pavo cristatus",
        description: "A large and colourful bird. The male is famous for its iridescent blue neck and elaborate train of ornamental feathers.",
        habitat: "Open forests, scrublands, grasslands and cultivated landscapes.",
        lifespan: "Approximately 10–20 years"
    },
    {
        name: "Indian-Pitta",
        scientific: "Pitta brachyura",
        description: "A colourful forest bird with a green back, blue tail, buff underparts and distinctive markings on its head.",
        habitat: "Moist forests, scrublands, gardens and dense undergrowth.",
        lifespan: "Approximately 5–8 years"
    },
    {
        name: "Indian-Roller",
        scientific: "Coracias benghalensis",
        description: "A striking bird known for its bright blue wings and spectacular rolling flight displays during the breeding season.",
        habitat: "Open countryside, grasslands, agricultural fields and roadside trees.",
        lifespan: "Approximately 5–10 years"
    },
    {
        name: "Jungle-Babbler",
        scientific: "Argya striata",
        description: "A social brownish bird that usually moves around in noisy groups. It is commonly known as the Seven Sisters in parts of India.",
        habitat: "Scrublands, gardens, open woodland and urban green spaces.",
        lifespan: "Approximately 5–10 years"
    },
    {
        name: "Northern-Lapwing",
        scientific: "Vanellus vanellus",
        description: "A wading bird with a distinctive long crest, rounded wings and contrasting black-and-white plumage.",
        habitat: "Wet grasslands, marshes, agricultural fields and open wetlands.",
        lifespan: "Approximately 8–15 years"
    },
    {
        name: "Red-Wattled-Lapwing",
        scientific: "Vanellus indicus",
        description: "A ground-dwelling wader with a black head, brown back and prominent red facial wattles. Its loud calls are very distinctive.",
        habitat: "Wetlands, open fields, grasslands and the edges of water bodies.",
        lifespan: "Approximately 8–12 years"
    },
    {
        name: "Ruddy-Shelduck",
        scientific: "Tadorna ferruginea",
        description: "A large orange-brown waterfowl with a pale head and darker flight feathers. It is often seen in pairs around water.",
        habitat: "Lakes, rivers, wetlands and open areas near water.",
        lifespan: "Approximately 10–15 years"
    },
    {
        name: "Rufous-Treepie",
        scientific: "Dendrocitta vagabunda",
        description: "A long-tailed bird with rufous-brown body plumage, a black head and greyish wings. It is active and often vocal.",
        habitat: "Open forests, gardens, wooded farmland and scrubland.",
        lifespan: "Approximately 8–12 years"
    },
    {
        name: "Sarus-Crane",
        scientific: "Antigone antigone",
        description: "A very tall crane with grey plumage and a striking red head and upper neck. It is often seen in pairs in open wetlands.",
        habitat: "Wetlands, marshes, flooded fields and agricultural landscapes.",
        lifespan: "Approximately 20–30 years"
    },
    {
        name: "White-Breasted-Kingfisher",
        scientific: "Halcyon smyrnensis",
        description: "A colourful kingfisher with a bright blue back, chestnut head and white breast. It hunts insects, fish and other small animals.",
        habitat: "Ponds, rivers, agricultural fields, gardens and open countryside.",
        lifespan: "Approximately 5–10 years"
    },
    {
        name: "White-Breasted-Waterhen",
        scientific: "Amaurornis phoenicurus",
        description: "A medium-sized waterbird with a dark body, white face and breast, and reddish undertail feathers.",
        habitat: "Marshes, ponds, wetlands, reed beds and waterlogged fields.",
        lifespan: "Approximately 5–10 years"
    },
    {
        name: "White-Wagtail",
        scientific: "Motacilla alba",
        description: "A slender black, white and grey bird with a long tail that constantly moves up and down while it walks.",
        habitat: "Wetlands, riverbanks, open fields, gardens and urban areas.",
        lifespan: "Approximately 5–10 years"
    }
];

// --------------------------------
// PAGE NAVIGATION
// --------------------------------

const navigationButtons = document.querySelectorAll(".nav-item");
const pages = document.querySelectorAll(".app-page");
const pageTitle = document.getElementById("pageTitle");

const pageNames = {
    identifyPage: "Identify a bird",
    speciesPage: "Species library",
    aboutPage: "About AVIAN VISION"
};

navigationButtons.forEach(button => {

    button.addEventListener("click", function () {

        const targetPage = this.dataset.page;

        pages.forEach(page => {
            page.classList.toggle("active", page.id === targetPage);
        });

        navigationButtons.forEach(nav => {
            nav.classList.toggle("active", nav === this);
        });

        pageTitle.textContent = pageNames[targetPage];

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    });

});

// --------------------------------
// SPECIES LIBRARY
// --------------------------------

function displaySpeciesOptions() {

    speciesSelect.innerHTML = `
        <option value="">Choose a bird species</option>
    `;

    birdSpecies.forEach(bird => {

        const option = document.createElement("option");

        option.value = bird.name;
        option.textContent = bird.name.replaceAll("-", " ");

        speciesSelect.appendChild(option);

    });

    speciesCount.textContent =
        `${birdSpecies.length} species available`;

}

function showSpeciesDetails(birdName) {

    if (!birdName) {

        speciesDetails.innerHTML = `
            <div class="species-detail-empty">
                <div class="empty-icon">◎</div>
                <h3>Select a bird species</h3>
                <p>
                    Choose a species from the dropdown above
                    to view its scientific name, description
                    and habitat.
                </p>
            </div>
        `;

        return;
    }

    const bird = birdSpecies.find(
        species => species.name === birdName
    );

    if (!bird) {
        return;
    }

    speciesDetails.innerHTML = "";

    // SPECIES HEADING

    const kicker = document.createElement("div");
    kicker.className = "species-detail-kicker";
    kicker.textContent = "SPECIES INFORMATION";

    // LOCAL BIRD PHOTOGRAPH

    const image = document.createElement("img");

    image.src = `/static/species_images/${bird.name}.jpg`;
    image.alt = bird.name.replaceAll("-", " ");
    image.loading = "lazy";

    image.style.display = "block";
    image.style.width = "100%";
    image.style.maxWidth = "650px";
    image.style.height = "320px";
    image.style.objectFit = "contain";
    image.style.objectPosition = "center";
    image.style.borderRadius = "12px";
    image.style.background = "#f2f5f0";
    image.style.margin = "15px 0 22px";

    image.onerror = function () {

        this.style.display = "none";

        console.error(
            "Could not load bird photograph:",
            this.src
        );

    };

    // COMMON NAME

    const name = document.createElement("h2");
    name.textContent = bird.name.replaceAll("-", " ");

    // SCIENTIFIC NAME

    const scientific = document.createElement("p");
    scientific.className = "species-scientific-name";
    scientific.textContent = bird.scientific;

    // ABOUT THIS BIRD

    const descriptionBlock = document.createElement("div");
    descriptionBlock.className = "species-info-block";

    const descriptionHeading = document.createElement("h4");
    descriptionHeading.textContent = "ABOUT THIS BIRD";

    const description = document.createElement("p");
    description.textContent = bird.description;

    descriptionBlock.appendChild(descriptionHeading);
    descriptionBlock.appendChild(description);

    // HABITAT

    const habitatBlock = document.createElement("div");
    habitatBlock.className = "species-info-block";

    const habitatHeading = document.createElement("h4");
    habitatHeading.textContent = "HABITAT";

    const habitat = document.createElement("p");
    habitat.textContent = bird.habitat;

    habitatBlock.appendChild(habitatHeading);
    habitatBlock.appendChild(habitat);

    // APPROXIMATE LIFESPAN

    const lifespanBlock = document.createElement("div");
    lifespanBlock.className = "species-info-block";

    const lifespanHeading = document.createElement("h4");
    lifespanHeading.textContent = "APPROXIMATE LIFESPAN";

    const lifespan = document.createElement("p");
    lifespan.textContent = bird.lifespan;

    lifespanBlock.appendChild(lifespanHeading);
    lifespanBlock.appendChild(lifespan);

    // ADD ALL DETAILS TO PAGE

    speciesDetails.appendChild(kicker);
    speciesDetails.appendChild(image);
    speciesDetails.appendChild(name);
    speciesDetails.appendChild(scientific);
    speciesDetails.appendChild(descriptionBlock);
    speciesDetails.appendChild(habitatBlock);
    speciesDetails.appendChild(lifespanBlock);

}

// --------------------------------
// SEARCH SPECIES BY NAME
// --------------------------------

speciesSearch.addEventListener("input", function () {

    const searchText = this.value.trim().toLowerCase();

    const matchingBirds = birdSpecies.filter(bird =>
        bird.name.replaceAll("-", " ")
            .toLowerCase()
            .includes(searchText)
    );

    speciesSelect.innerHTML = "";

    if (matchingBirds.length === 0) {

        const option = document.createElement("option");

        option.value = "";
        option.textContent = "No matching species found";

        speciesSelect.appendChild(option);

        speciesCount.textContent = "No species found";

        showSpeciesDetails("");

        return;
    }

    const defaultOption = document.createElement("option");

    defaultOption.value = "";
    defaultOption.textContent = "Choose a bird species";

    speciesSelect.appendChild(defaultOption);

    matchingBirds.forEach(bird => {

        const option = document.createElement("option");

        option.value = bird.name;
        option.textContent = bird.name.replaceAll("-", " ");

        speciesSelect.appendChild(option);

    });

    speciesCount.textContent =
        `${matchingBirds.length} matching species`;

    showSpeciesDetails("");

});

// --------------------------------
// DISPLAY SELECTED BIRD
// --------------------------------

speciesSelect.addEventListener("change", function () {

    showSpeciesDetails(this.value);

});

// INITIALIZE SPECIES LIBRARY

displaySpeciesOptions();

// --------------------------------
// IMAGE SELECTION
// --------------------------------

function selectImages(files) {

    const validFiles = [];
    const errors = [];

    Array.from(files).forEach(file => {

        if (!file.type.startsWith("image/")) {

            errors.push(`${file.name}: Not an image file.`);
            return;

        }

        if (file.size > 30 * 1024 * 1024) {

            errors.push(`${file.name}: File exceeds 30 MB.`);
            return;

        }

        const alreadySelected = selectedFiles.some(existing =>
            existing.name === file.name &&
            existing.size === file.size &&
            existing.lastModified === file.lastModified
        );

        if (!alreadySelected) {
            validFiles.push(file);
        }

    });

    if (errors.length > 0) {
        alert(errors.join("\n"));
    }

    selectedFiles = [...selectedFiles, ...validFiles];

    imageInput.value = "";

    renderSelectedImages();

}

// --------------------------------
// RENDER SELECTED IMAGES
// --------------------------------

function renderSelectedImages() {

    fileName.textContent =
        selectedFiles.length === 0
            ? "No images selected"
            : `${selectedFiles.length} image(s) selected`;

    imageGallery.innerHTML = "";
    result.innerHTML = "";
    loading.textContent = "";

    predictButton.disabled = selectedFiles.length === 0;

    if (selectedFiles.length === 0) {

        result.innerHTML = `
            <div class="empty-result">
                <div class="empty-icon">◎</div>
                <h3>Waiting for an image</h3>
                <p>
                    Upload a photograph to see the predicted
                    bird species and confidence scores.
                </p>
            </div>
        `;

    }

    selectedFiles.forEach((file, index) => {

        const card = document.createElement("div");
        card.className = "image-preview-card";

        const imageWrapper = document.createElement("div");
        imageWrapper.className = "preview-image-wrapper";

        const image = document.createElement("img");
        image.alt = file.name;

        const reader = new FileReader();

        reader.onload = function(event) {
            image.src = event.target.result;
        };

        reader.onerror = function() {
            console.error("Could not preview:", file.name);
        };

        reader.readAsDataURL(file);

        // REMOVE IMAGE BUTTON

        const removeButton = document.createElement("button");

        removeButton.type = "button";
        removeButton.className = "remove-image-button";
        removeButton.textContent = "×";
        removeButton.title = "Remove image";

        removeButton.addEventListener("click", function() {

            selectedFiles.splice(index, 1);

            renderSelectedImages();

        });

        const name = document.createElement("p");
        name.textContent = file.name;

        imageWrapper.appendChild(image);
        imageWrapper.appendChild(removeButton);

        card.appendChild(imageWrapper);
        card.appendChild(name);

        imageGallery.appendChild(card);

    });

}

// --------------------------------
// IMAGE INPUT EVENT
// --------------------------------

imageInput.addEventListener("change", function(event) {

    const files = Array.from(event.target.files || []);

    console.log("Images selected:", files.length);

    if (files.length > 0) {
        selectImages(files);
    }

});

// --------------------------------
// DRAG AND DROP
// --------------------------------

dropZone.addEventListener("dragover", function(event) {

    event.preventDefault();

    dropZone.classList.add("drag-active");

});

dropZone.addEventListener("dragleave", function() {

    dropZone.classList.remove("drag-active");

});

dropZone.addEventListener("drop", function(event) {

    event.preventDefault();

    dropZone.classList.remove("drag-active");

    selectImages(event.dataTransfer.files);

});

// --------------------------------
// DISPLAY PREDICTION RESULTS
// --------------------------------

function displayResults(data) {

    result.innerHTML = "";

    const heading = document.createElement("h3");
    heading.textContent = "Bird Recognition Results";

    result.appendChild(heading);

    data.results.forEach((item, index) => {

        const card = document.createElement("div");
        card.className = "result-card";

        const title = document.createElement("h4");

        title.textContent =
            `Image ${index + 1}: ${item.filename}`;

        card.appendChild(title);

        if (item.error) {

            const error = document.createElement("p");
            error.textContent = item.error;

            card.appendChild(error);

        } else {

            item.predictions.forEach((prediction, rank) => {

                const predictionItem = document.createElement("div");
                predictionItem.className = "prediction-item";

                const birdName = document.createElement("span");

                birdName.textContent =
                    `${rank + 1}. ${prediction.bird.replaceAll("-", " ")}`;

                const confidence = document.createElement("strong");

                confidence.textContent =
                    `${prediction.confidence}%`;

                predictionItem.appendChild(birdName);
                predictionItem.appendChild(confidence);

                card.appendChild(predictionItem);

                // CONFIDENCE BAR

                const barBackground = document.createElement("div");

                barBackground.style.height = "6px";
                barBackground.style.background = "#e4e9df";
                barBackground.style.borderRadius = "10px";
                barBackground.style.margin = "5px 0 10px";
                barBackground.style.overflow = "hidden";

                const bar = document.createElement("div");

                bar.style.height = "100%";

                bar.style.width =
                    `${Math.min(100, Math.max(0, prediction.confidence))}%`;

                bar.style.background = "#34765a";
                bar.style.borderRadius = "10px";

                barBackground.appendChild(bar);

                card.appendChild(barBackground);

            });

        }

        result.appendChild(card);

    });

}

// --------------------------------
// BIRD PREDICTION
// --------------------------------

async function predictBird() {

    if (selectedFiles.length === 0) {

        alert("Please select at least one bird image.");
        return;

    }

    const formData = new FormData();

    selectedFiles.forEach(file => {
        formData.append("images", file);
    });

    predictButton.disabled = true;

    loading.textContent =
        `Identifying ${selectedFiles.length} image(s)...`;

    result.innerHTML = "";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed.");
        }

        if (!Array.isArray(data.results)) {
            throw new Error("Unexpected response from the server.");
        }

        loading.textContent = "";

        displayResults(data);

    } catch (error) {

        loading.textContent = "";

        result.textContent =
            "Something went wrong: " + error.message;

    } finally {

        predictButton.disabled = selectedFiles.length === 0;

    }

}