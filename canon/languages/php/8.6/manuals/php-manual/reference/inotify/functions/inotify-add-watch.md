<!-- Source: PHP Documentation, php/doc-en, reference/inotify/functions/inotify-add-watch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inotify_add_watch

Add a watch to an initialized inotify instance

# Description

    int inotify_add_watch(resource $inotify_instance, string $pathname, int $mask)

`inotify_add_watch` adds a new watch or modify an existing watch for the file or directory specified in `pathname`.

Using `inotify_add_watch` on a watched object replaces the existing watch. Using the `IN_MASK_ADD` constant adds (OR) events to the existing watch.

# Parameters

`inotify_instance`  

`pathname`  
File or directory to watch

`mask`  
Events to watch for. See [Predefined Constants](#inotify.constants).

# Return Values

The return value is a unique (inotify instance wide) watch descriptor, .

# See Also

inotify_init
