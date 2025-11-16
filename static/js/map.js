const map = L.map('map', {
    center: [0, 0],
    zoom: 2,
    worldCopyJump: false,
    maxBounds: [[-90, -180], [90, 180]],
    minZoom: 2
}).setView([0, 0], 2);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© OpenStreetMap contributors',
    noWrap: true,
    bounds: [[-90, -180], [90, 180]]
}).addTo(map);

function getCountryCode(feature) {
    if (feature.properties.ISO_A2) {
        return feature.properties.ISO_A2;
    } else if (feature.properties.iso_a2) {
        return feature.properties.iso_a2;
    } else if (feature.properties.ADMIN) {
        return feature.properties.ADMIN;
    } else {
        console.error('Unable to find country code for:', feature);
        return 'unknown';
    }
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleString();
}

function onCountryClick(e) {
    const countryCode = getCountryCode(e.target.feature);
    console.log('Clicked country:', countryCode);
    
    fetch(`/api/news/${countryCode}`)
        .then(response => {
            if (!response.ok) {
                throw new Error('No news found for this country');
            }
            return response.json();
        })
        .then(news => {
            const popupContent = `
                <h3>${e.target.feature.properties.ADMIN || 'Unknown Country'}</h3>
                <div style="max-height: 300px; overflow-y: auto;">
                    ${news.map(item => `
                        <div style="margin-bottom: 10px; border-bottom: 1px solid #ccc; padding-bottom: 10px;">
                            <div style="display: flex; align-items: start;">
                                ${item.thumbnail ? `
                                    <img src="${item.thumbnail}" alt="${item.title}" style="width: 100px; height: auto; margin-right: 10px;">
                                ` : ''}
                                <div>
                                    <a href="${item.link}" target="_blank" style="font-weight: bold; text-decoration: none; color: #333;">${item.title}</a>
                                    <p style="margin: 5px 0; font-size: 0.8em; color: #666;">
                                        Source: ${item.source}<br>
                                        Published: ${item.published ? formatDate(item.published) : 'Unknown'}
                                    </p>
                                </div>
                            </div>
                        </div>
                    `).join('')}
                </div>
            `;
            L.popup({maxWidth: 500})
                .setLatLng(e.latlng)
                .setContent(popupContent)
                .openOn(map);
        })
        .catch(error => {
            console.error('Error fetching news:', error);
            L.popup()
                .setLatLng(e.latlng)
                .setContent('No news available for this country')
                .openOn(map);
        });
}

fetch('/static/data/countries.geojson')
    .then(response => response.json())
    .then(data => {
        L.geoJSON(data, {
            style: function(feature) {
                const countryCode = getCountryCode(feature);
                const hasNews = countriesWithNews.includes(countryCode);
                return {
                    fillColor: hasNews ? 'transparent' : '#A1A1A1',
                    weight: 1,
                    opacity: 1,
                    color: 'black',
                    fillOpacity: hasNews ? 0 : 0.5
                };
            },
            onEachFeature: (feature, layer) => {
                layer.on('click', onCountryClick);
            }
        }).addTo(map);
    });