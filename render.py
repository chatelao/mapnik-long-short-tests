import mapnik

def render_map():
    # Map dimensions
    width = 800
    height = 600

    # Initialize map
    m = mapnik.Map(width, height)

    # Load stylesheet
    mapnik.load_map(m, 'style.xml')

    # Set map envelope to zoom in on the data
    # Coordinates in data.geojson are roughly [0.0, 0.0] to [0.1, 0.02]
    # We add a small margin
    bbox = mapnik.Box2d(-0.01, -0.01, 0.11, 0.03)
    m.zoom_to_box(bbox)

    # Render to file
    mapnik.render_to_file(m, 'output.png', 'png')
    print("Map rendered successfully to output.png")

if __name__ == "__main__":
    render_map()
