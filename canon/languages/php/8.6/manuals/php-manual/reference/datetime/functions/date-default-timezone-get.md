<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/date-default-timezone-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

date_default_timezone_get

Gets the default timezone used by all date/time functions in a script

# Description

    string date_default_timezone_get()

In order of preference, this function returns the default timezone by:

- Reading the timezone set using the `date_default_timezone_set` function (if any)

- Reading the value of the [date.timezone](#ini.date.timezone) ini option (if set)

If none of the above succeed, date_default_timezone_get will return a default timezone of `UTC`.

# Parameters

# Return Values

Returns a `string`.

# Examples

<div class="example">

<div class="title">

Getting the default timezone

</div>

```
<?php
date_default_timezone_set('Europe/London');

if (date_default_timezone_get()) {
    echo 'date_default_timezone_set: ' . date_default_timezone_get() . "\n";
}

if (ini_get('date.timezone')) {
    echo 'date.timezone: ' . ini_get('date.timezone');
}

    
```

    date_default_timezone_set: Europe/London
    date.timezone: Europe/London

        

</div>

<div class="example">

<div class="title">

Getting the abbreviation of a timezone

</div>

```
<?php
date_default_timezone_set('America/Los_Angeles');
$ts = mktime(0, 0, 0, 1, 1, 2024);
echo date_default_timezone_get() . ' => ' . date('e') . ' => ' . date('T', $ts);

    
```

    America/Los_Angeles => America/Los_Angeles => PST

        

</div>

# See Also

`date_default_timezone_set`, [???](#timezones)
