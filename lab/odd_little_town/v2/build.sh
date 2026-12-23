# joins the engine, the sets named in line 1 of story.js ("// sets: button snow"), stage.js when the story has a line "// stage", and the story
s=$(sed -n '1s#^// sets: *##p' story.js); g=; grep -q '^// stage' story.js && g=stage.js
cat engine.js post.js sets.js $(for x in $s; do echo sets_$x.js; done) $g story.js > scene.js
