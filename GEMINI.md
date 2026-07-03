# Goal

Write a minimal GitHub CICD pipeling to test this idea:

## Idea

With the following Mapnik rendering rule, the long name can be displayed by default, and if there is not enough space, a shortened name could be provided:

#roads-text-name {
::long {
text-name: "[name_long]";
text-placement: line;
text-allow-overlap: false;
}
::short {
text-name: "[name_short]";
text-placement: line;
text-allow-overlap: false;
}
}

## Howto

- Try to render a minimal, static setup of text from this github repo with github action workflows to verify if the mapping works.
- Provide the intermediate and final resulting outputs as downloadable assets.

# Background
- Trying to prove the https://github.com/giggls/osml10n/issues/58 idea.
