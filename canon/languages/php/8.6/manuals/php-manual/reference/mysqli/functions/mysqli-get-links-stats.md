<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/functions/mysqli-get-links-stats.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_get_links_stats

Return information about open and cached links

# Description

    array mysqli_get_links_stats()

`mysqli_get_links_stats` returns information about open and cached MySQL links.

# Parameters

# Return Values

`mysqli_get_links_stats` returns an associative array with three elements, keyed as follows:

`total`  
An `int` indicating the total number of open links in any state.

`active_plinks`  
An `int` representing the number of active persistent connections.

`cached_plinks`  
An `int` representing the number of inactive persistent connections.
