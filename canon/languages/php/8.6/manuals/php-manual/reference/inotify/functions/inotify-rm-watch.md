<!-- Source: PHP Documentation, php/doc-en, reference/inotify/functions/inotify-rm-watch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inotify_rm_watch

Remove an existing watch from an inotify instance

# Description

    bool inotify_rm_watch(resource $inotify_instance, int $watch_descriptor)

`inotify_rm_watch` removes the watch `watch_descriptor` from the inotify instance `inotify_instance`.

# Parameters

`inotify_instance`  

`watch_descriptor`  
Watch to remove from the instance

# Return Values

# See Also

inotify_init
