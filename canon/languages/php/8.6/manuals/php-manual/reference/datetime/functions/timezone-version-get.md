<!-- Source: PHP Documentation, php/doc-en, reference/datetime/functions/timezone-version-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

timezone_version_get

Gets the version of the timezonedb

# Description

    string timezone_version_get()

Returns the current version of the timezonedb.

# Parameters

# Return Values

Returns a `string` in the format `YYYY.increment`, such as `2022.2`.

If you have a timezone database version that is old (for example, it doesn't show the current year), then you can update the timezone information by either upgrading your PHP version, or installing the [timezonedb](https://pecl.php.net/package/timezonedb) PECL package.

Some Linux distributions patch PHP's date/time support to use an alternative source for timezone information. In which case this function will return `0.system`. You are encouraged to install the [timezonedb](https://pecl.php.net/package/timezonedb) PECL package in that case as well.

# Examples

<div class="example">

<div class="title">

Getting the timezonedb version

</div>

```
<?php
echo timezone_version_get();

    
```

    2022.2

        

</div>

# See Also

[List of Supported Timezones](#timezones)
