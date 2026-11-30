# Exemplar: review note on Effects for user actions

This `useEffect` sets `submitted` to true and then posts the form when `submitted` changes. The post runs because of a state change, not because the user clicked, so a re-render or a remount could send it again. Move the post into the submit handler, call it directly from the click, and drop the state flag.
