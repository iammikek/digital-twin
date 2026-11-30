<!-- Source: PHP Documentation, php/doc-en, reference/pcre/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

<div class="example">

<div class="title">

Examples of valid patterns

</div>

- `/<\/\w+>/`

- `|(\d{3})-\d+|Sm`

- `/^(?i)php[34]/`

- `{^\s+(\s+)?$}`

</div>

<div class="example">

<div class="title">

Examples of invalid patterns

</div>

- `/href='(.*)'` - missing ending delimiter

- `/\w+\s*\w+/J` - unknown modifier 'J'

- `1-\d3-\d3-\d4|` - missing starting delimiter

</div>
