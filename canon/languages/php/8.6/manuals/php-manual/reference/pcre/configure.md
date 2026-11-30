<!-- Source: PHP Documentation, php/doc-en, reference/pcre/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

The PCRE extension is a core PHP extension and is always enabled.

By default, the extension uses a bundled version of the PCRE2 library. On non-Windows systems, an external PCRE2 library can be used instead with the `--with-external-pcre` configuration option. The minimum supported version is 10.30. Windows builds always use the bundled library.

PCRE2's just-in-time (JIT) compilation is enabled by default. It can be disabled with the `--without-pcre-jit` configuration option.

PCRE2 is an active project, and as it changes, so does the PHP functionality that relies upon it. It is possible that certain parts of the PHP documentation are outdated. For a list of changes, see the [PCRE2 library changelog](https://github.com/PCRE2Project/pcre2/blob/master/NEWS). The upgrade history of the bundled library is listed below:

| PHP Version | Updated PCRE Version | Notes |
|----|----|----|
| 8.4.0 | 10.44 |  |
| 8.3.0 | 10.42 |  |
| 8.2.0 | 10.40 |  |
| 8.1.1 | 10.39 |  |
| 8.1.0 | 10.37 |  |
| 7.4.12, 8.0.0 | 10.35 |  |
| 7.4.6 | 10.34 |  |
| 7.4.0 | 10.33 |  |
| 7.3.0 | 10.32 |  |
| 7.2.0 | 8.41 |  |
| 7.0.3 | 8.38 | See CVE-2015-8383, CVE-2015-8386, CVE-2015-8387, CVE-2015-8389, CVE-2015-8390, CVE-2015-8391, CVE-2015-8393, CVE-2015-8394 |
| 7.0.0 | 8.37 | See CVE-2015-2325, CVE-2015-2326 |

Upgrade history of the bundled PCRE library
