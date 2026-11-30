<!-- Source: PHP Documentation, php/doc-en, reference/stream/filters.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Stream Filters

A `filter` is a final piece of code which may perform operations on data as it is being read from or written to a stream. Any number of filters may be stacked onto a stream. Custom filters can be defined in a PHP script using `stream_filter_register` or in an extension. To access the list of currently registered filters, use `stream_get_filters`.
