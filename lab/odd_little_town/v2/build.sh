# joins the engine, the sets named in the first line of story.js ("// sets: button snow") and the story
s=$(sed -n '1s#^// sets: *##p' story.js)
cat engine.js sets.js $(for x in $s; do echo sets_$x.js; done) story.js > scene.js
