<!-- Source: PHP Documentation, php/doc-en, features/commandline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Using PHP from the command line

## Introduction

The main focus of CLI SAPI is for developing shell applications with PHP. There are quite a few differences between the CLI SAPI and other SAPIs which are explained in this chapter. It is worth mentioning that CLI and CGI are different SAPIs although they do share many of the same behaviors.

The CLI SAPI is enabled by default using `--enable-cli`, but may be disabled using the `--disable-cli` option when running `./configure`.

The name, location and existence of the CLI/CGI binaries will differ depending on how PHP is installed on your system. By default when executing `make`, both the CGI and CLI are built and placed as `sapi/cgi/php-cgi` and `sapi/cli/php` respectively, in your PHP source directory. You will note that both are named `php`. What happens during `make install` depends on your configure line. If a module SAPI is chosen during configure, such as apxs, or the `--disable-cgi` option is used, the CLI is copied to `{PREFIX}/bin/php` during `make install` otherwise the CGI is placed there. So, for example, if `--with-apxs` is in your configure line then the CLI is copied to `{PREFIX}/bin/php` during `make install`. If you want to override the installation of the CGI binary, use `make install-cli` after `make install`. Alternatively you can specify `--disable-cgi` in your configure line.

> [!NOTE]
> Because both `--enable-cli` and `--enable-cgi` are enabled by default, simply having `--enable-cli` in your configure line does not necessarily mean the CLI will be copied as `{PREFIX}/bin/php` during `make install`.

The CLI binary is distributed in the main folder as `php.exe` on Windows. The CGI version is distributed as `php-cgi.exe`. Additionally, a `php-win.exe` is distributed if PHP is configured using `--enable-cli-win32`. This does the same as the CLI version, except that it doesn't output anything and thus provides no console.

> [!NOTE]
> From a shell, typing `php -v` will tell you whether `php` is CGI or CLI. See also the function `php_sapi_name` and the constant `PHP_SAPI`.

> [!NOTE]
> A Unix `man`ual page is available by typing `man php` in the shell environment.

## Differences from other SAPIs

Remarkable differences of the CLI SAPI compared to other SAPIs:

- Unlike the CGI SAPI, no headers are written to the output.

  Though the CGI SAPI provides a way to suppress HTTP headers, there's no equivalent switch to enable them in the CLI SAPI.

  CLI is started up in quiet mode by default, though the `-q` and `--no-header` switches are kept for compatibility so that it is possible to use older CGI scripts.

  It does not change the working directory to that of the script. (`-C` and `--no-chdir` switches kept for compatibility)

  Plain text error messages (no HTML formatting).

- There are certain `php.ini` directives which are overridden by the CLI SAPI because they do not make sense in shell environments:

  <table>
  <caption>Overridden <code>php.ini</code> directives</caption>
  <thead>
  <tr>
  <th>Directive</th>
  <th>CLI SAPI default value</th>
  <th>Comment</th>
  </tr>
  </thead>
  <tbody>
  <tr>
  <td><a href="#ini.html-errors">html_errors</a></td>
  <td><code>false</code></td>
  <td>Defaults to <code>false</code>, as it can be quite hard to read error messages in the shell environment when they are cluttered up with uninterpreted HTML tags.</td>
  </tr>
  <tr>
  <td><a href="#ini.implicit-flush">implicit_flush</a></td>
  <td><code>true</code></td>
  <td>In a shell environment, it is usually desirable for output, such as from <code>print</code>, <code>echo</code> and friends, to be displayed immediately, and not held in a buffer. Nonetheless, it is still possible to use <a href="#ref.outcontrol">output buffering</a> to defer or manipulate standard output.</td>
  </tr>
  <tr>
  <td><a href="#ini.max-execution-time">max_execution_time</a></td>
  <td>0 (unlimited)</td>
  <td>PHP in a shell environment tends to be used for a much more diverse range of purposes than typical Web-based scripts, and as these can be very long-running, the maximum execution time is set to unlimited.</td>
  </tr>
  <tr>
  <td><a href="#ini.register-argc-argv">register_argc_argv</a></td>
  <td><code>true</code></td>
  <td><p>Setting this to <code>true</code> means that scripts executed via the CLI SAPI always have access to <em>argc</em> (number of arguments passed to the application) and <em>argv</em> (array of the actual arguments).</p>
  <p>The PHP variables <code>$argc</code> and <code>$argv</code> are automatically set to the appropriate values when using the CLI SAPI. These values can also be found in the <code>$_SERVER</code> array, for example: <code>$_SERVER['argv']</code>.</p>
  <div class="warning">
  <div class="title">
  &#10;</div>
  <p>The presence of <code>$argv</code> or <code>$_SERVER['argv']</code> is not a reliable indication that a script is being run from the command line because they may be set in other contexts when <a href="#ini.register-argc-argv">register_argc_argv</a> is enabled. The value returned by <code>php_sapi_name</code> should be checked instead.</p>
  <div class="informalexample">
  <pre role="php"><code>&lt;?php
  &#10;if (php_sapi_name() === &#39;cli&#39;) {
      echo &quot;This is being run from the command line!\n&quot;;
  }
  &#10;             </code></pre>
  </div>
  </div></td>
  </tr>
  <tr>
  <td><a href="#ini.output-buffering">output_buffering</a></td>
  <td><code>false</code></td>
  <td><p>Although the <code>php.ini</code> setting is hardcoded to <code>false</code>, the <a href="#book.outcontrol">Output buffering</a> functions are available.</p></td>
  </tr>
  <tr>
  <td><a href="#ini.max-input-time">max_input_time</a></td>
  <td><code>false</code></td>
  <td><p>The PHP CLI does not support GET, POST or file uploads.</p></td>
  </tr>
  </tbody>
  </table>

  > [!NOTE]
  > These directives cannot be initialized with another value from the configuration file `php.ini` or a custom one (if specified). This limitation is because the values are applied after all configuration files have been parsed. However, their values can be changed during runtime (although this is not sensible for all of them, such as [register_argc_argv](#ini.register-argc-argv)).

  > [!NOTE]
  > It is recommended to set [ignore_user_abort](#ini.ignore-user-abort) for command line scripts. See `ignore_user_abort` for more information.

- To ease working in the shell environment, a number of constants are defined for [I/O streams ](#features.commandline.io-streams).

- The CLI SAPI does **not** change the current directory to the directory of the executed script.

  <div class="example">

  <div class="title">

  Example showing the difference to the CGI SAPI:

  </div>

  ```
  <?php
  // Our simple test application named test.php
  echo getcwd(), "\n";
  ?>

        
  ```

  When using the CGI version, the output is:

      $ pwd
      /tmp

      $ php -q another_directory/test.php
      /tmp/another_directory

            

  This clearly shows that PHP changes its current directory to the one of the executed script.

  Using the CLI SAPI yields:

      $ pwd
      /tmp

      $ php -f another_directory/test.php
      /tmp

            

  This allows greater flexibility when writing shell tools in PHP.

  </div>

  > [!NOTE]
  > The CGI SAPI supports this CLI SAPI behavior by means of the `-C` switch when run from the command line.

## Command line options

The list of command line options provided by the PHP binary can be queried at any time by running PHP with the `-h` switch:

    Usage: php [options] [-f] <file> [--] [args...]
       php [options] -r <code> [--] [args...]
       php [options] [-B <begin_code>] -R <code> [-E <end_code>] [--] [args...]
       php [options] [-B <begin_code>] -F <file> [-E <end_code>] [--] [args...]
       php [options] -- [args...]
       php [options] -a

      -a               Run interactively
      -c <path>|<file> Look for php.ini file in this directory
      -n               No php.ini file will be used
      -d foo[=bar]     Define INI entry foo with value 'bar'
      -e               Generate extended information for debugger/profiler
      -f <file>        Parse and execute <file>.
      -h               This help
      -i               PHP information
      -l               Syntax check only (lint)
      -m               Show compiled in modules
      -r <code>        Run PHP <code> without using script tags <?..?>
      -B <begin_code>  Run PHP <begin_code> before processing input lines
      -R <code>        Run PHP <code> for every input line
      -F <file>        Parse and execute <file> for every input line
      -E <end_code>    Run PHP <end_code> after processing all input lines
      -H               Hide any passed arguments from external tools.
      -S <addr>:<port> Run with built-in web server.
      -t <docroot>     Specify document root <docroot> for built-in web server.
      -s               Output HTML syntax highlighted source.
      -v               Version number
      -w               Output source with stripped comments and whitespace.

      args...          Arguments passed to script. Use -- args when first argument
                       starts with - or script is read from stdin

      --ini            Show configuration file names

      --rf <name>      Show information about function <name>.
      --rc <name>      Show information about class <name>.
      --re <name>      Show information about extension <name>.
      --rz <name>      Show information about Zend extension <name>.
      --ri <name>      Show configuration for extension <name>.

       

<table>
<caption>Command line options</caption>
<thead>
<tr>
<th>Option</th>
<th>Long Option</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>-a</td>
<td>--interactive</td>
<td><p>Run PHP interactively. For more information, see the <a href="#features.commandline.interactive">Interactive shell</a> section.</p></td>
</tr>
<tr>
<td>-b</td>
<td>--bindpath</td>
<td><p>Bind Path for external FASTCGI Server mode (CGI only).</p></td>
</tr>
<tr>
<td>-C</td>
<td>--no-chdir</td>
<td><p>Do not chdir to the script's directory (CGI only).</p></td>
</tr>
<tr>
<td>-q</td>
<td>--no-header</td>
<td><p>Quiet-mode. Suppress HTTP header output (CGI only).</p></td>
</tr>
<tr>
<td>-T</td>
<td>--timing</td>
<td><p>Measure execution time of script repeated <code>count</code> times (CGI only).</p></td>
</tr>
<tr>
<td>-c</td>
<td>--php-ini</td>
<td><p>Specifies either a directory in which to look for <code>php.ini</code>, or a custom <code>INI</code> file (which does not need to be named <code>php.ini</code>), e.g.:</p>
<div class="informalexample">
<pre><code>$ php -c /custom/directory/ my_script.php
&#10;$ php -c /custom/directory/custom-file.ini my_script.php
&#10;         </code></pre>
</div>
<p>If this option is not specified, <code>php.ini</code> is searched for in the <a href="#configuration.file">default locations</a>.</p></td>
</tr>
<tr>
<td>-n</td>
<td>--no-php-ini</td>
<td><p>Ignore <code>php.ini</code> completely.</p></td>
</tr>
<tr>
<td>-d</td>
<td>--define</td>
<td><p>Set a custom value for any of the configuration directives allowed in <code>php.ini</code>. The syntax is:</p>
<pre><code> 
 -d configuration_directive[=value]
 &#10;         </code></pre>
<div class="example">
<div class="title">
Example of using <code>-d</code> to set an INI setting
</div>
<pre><code># Omitting the value part will set the given configuration directive to &quot;1&quot;
$ php -d max_execution_time
        -r &#39;$foo = ini_get(&quot;max_execution_time&quot;); var_dump($foo);&#39;
string(1) &quot;1&quot;
&#10;# Passing an empty value part will set the configuration directive to &quot;&quot;
php -d max_execution_time=
        -r &#39;$foo = ini_get(&quot;max_execution_time&quot;); var_dump($foo);&#39;
string(0) &quot;&quot;
&#10;# The configuration directive will be set to anything passed after the &#39;=&#39; character
$  php -d max_execution_time=20
        -r &#39;$foo = ini_get(&quot;max_execution_time&quot;); var_dump($foo);&#39;
string(2) &quot;20&quot;
$  php
        -d max_execution_time=doesntmakesense
        -r &#39;$foo = ini_get(&quot;max_execution_time&quot;); var_dump($foo);&#39;
string(15) &quot;doesntmakesense&quot;
&#10;         </code></pre>
</div></td>
</tr>
<tr>
<td>-e</td>
<td>--profile-info</td>
<td><p>Activate the extended information mode, to be used by a debugger/profiler.</p></td>
</tr>
<tr>
<td>-f</td>
<td>--file</td>
<td><p>Parse and execute the specified file. The <code>-f</code> is optional and may be omitted - providing just the filename to execute is sufficient.</p></td>
</tr>
<tr>
<td>-h and -?</td>
<td>--help and --usage</td>
<td>Output a list of command line options with one-line descriptions of what they do.</td>
</tr>
<tr>
<td>-i</td>
<td>--info</td>
<td>Calls <code>phpinfo</code>, and prints out the results. If PHP is not working correctly, it is advisable to use the command <code>php -i</code> and see whether any error messages are printed out before or in place of the information tables. Beware that when using the CGI mode the output is in HTML and therefore very large.</td>
</tr>
<tr>
<td>-l</td>
<td>--syntax-check</td>
<td><p>Syntax check but do not execute the given PHP code. The input from standard input will be processed if no filenames are specified, otherwise each filename will be checked. On success, the text <code>No syntax errors detected in &lt;filename&gt;</code> is written to standard output. On failure, the text <code>Errors parsing &lt;filename&gt;</code> is written to standard output in addition to the internal parser error. If any failures are found in the specified files (or standard input), the shell return code is set to <code>-1</code>, otherwise the shell return code is set to <code>0</code>.</p>
<p>This option won't find fatal errors (like undefined functions) that require executing the code.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Prior to PHP 8.3.0, it was only possible to specify one filename to be checked.</p>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p>This option does not work together with the <code>-r</code> option.</p>
</div></td>
</tr>
<tr>
<td>-m</td>
<td>--modules</td>
<td><div class="example">
<div class="title">
Printing built-in (and loaded) PHP and Zend modules
</div>
<pre><code>$ php -m
[PHP Modules]
xml
tokenizer
standard
session
posix
pcre
overload
mysql
mbstring
ctype
&#10;[Zend Modules]
&#10;         </code></pre>
</div></td>
</tr>
<tr>
<td>-r</td>
<td>--run</td>
<td><p>Allows execution of PHP included directly on the command line. The PHP start and end tags (<code>&lt;?php</code> and <code>?&gt;</code>) are <strong>not needed</strong> and will cause a parse error if present.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>Care must be taken when using this form of PHP not to collide with command line variable substitution done by the shell.</p>
<div class="example">
<div class="title">
Getting a syntax error when using double quotes
</div>
<pre><code>$ php -r &quot;$foo = get_defined_constants();&quot;
PHP Parse error:  syntax error, unexpected &#39;=&#39; in Command line code on line 1
&#10;Parse error: syntax error, unexpected &#39;=&#39; in Command line code on line 1
&#10;          </code></pre>
</div>
<p>The problem here is that sh/bash performs variable substitution even when using double quotes <code>"</code>. Since the variable <code>$foo</code> is unlikely to be defined, it expands to nothing which results in the code passed to PHP for execution actually reading:</p>
<div class="informalexample">
<pre><code>$ php -r &quot; = get_defined_constants();&quot;
&#10;          </code></pre>
</div>
<p>The correct way would be to use single quotes <code>'</code>. Variables in single-quoted strings are not expanded by sh/bash.</p>
<div class="example">
<div class="title">
Using single quotes to prevent the shell's variable substitution
</div>
<pre><code>$ php -r &#39;$foo = get_defined_constants(); var_dump($foo);&#39;
array(370) {
  [&quot;E_ERROR&quot;]=&gt;
  int(1)
  [&quot;E_WARNING&quot;]=&gt;
  int(2)
  [&quot;E_PARSE&quot;]=&gt;
  int(4)
  [&quot;E_NOTICE&quot;]=&gt;
  int(8)
  [&quot;E_CORE_ERROR&quot;]=&gt;
  [...]
&#10;          </code></pre>
</div>
<p>If using a shell other than sh/bash, further issues might be experienced - if appropriate, a bug report should be opened at <a href="https://github.com/php/php-src/issues">https://github.com/php/php-src/issues</a>. It is still easy to run into trouble when trying to use variables (shell or PHP) in command-line code, or using backslashes for escaping, so take great care when doing so. You have been warned!</p>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p><code>-r</code> is available in the CLI SAPI, but not in the <em>CGI</em> SAPI.</p>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p>This option is only intended for very basic code, so some configuration directives (such as <a href="#ini.auto-prepend-file">auto_prepend_file</a> and <a href="#ini.auto-append-file">auto_append_file</a>) are ignored in this mode.</p>
</div></td>
</tr>
<tr>
<td>-B</td>
<td>--process-begin</td>
<td><p>PHP code to execute before processing stdin.</p></td>
</tr>
<tr>
<td>-R</td>
<td>--process-code</td>
<td><p>PHP code to execute for every input line.</p>
<p>There are two special variables available in this mode: <code>$argn</code> and <code>$argi</code>. <code>$argn</code> will contain the line PHP is processing at that moment, while <code>$argi</code> will contain the line number.</p></td>
</tr>
<tr>
<td>-F</td>
<td>--process-file</td>
<td><p>PHP file to execute for every input line.</p></td>
</tr>
<tr>
<td>-E</td>
<td>--process-end</td>
<td><p>PHP code to execute after processing the input.</p>
<div class="example">
<div class="title">
Using the <code>-B</code>, <code>-R</code> and <code>-E</code> options to count the number of lines of a project.
</div>
<pre><code>$ find my_proj | php -B &#39;$l=0;&#39; -R &#39;$l += count(@file($argn));&#39; -E &#39;echo &quot;Total Lines: $l\n&quot;;&#39;
Total Lines: 37328
&#10;         </code></pre>
</div></td>
</tr>
<tr>
<td>-S</td>
<td>--server</td>
<td><p>Starts <a href="#features.commandline.webserver">built-in web server</a>.</p></td>
</tr>
<tr>
<td>-t</td>
<td>--docroot</td>
<td>Specifies document root for <a href="#features.commandline.webserver">built-in web server</a>.</td>
</tr>
<tr>
<td>-s</td>
<td>--syntax-highlight and --syntax-highlighting</td>
<td><p>Display colour syntax highlighted source.</p>
<p>This option uses the internal mechanism to parse the file and writes an HTML highlighted version of it to standard output. Note that all it does is generate a block of <code>&lt;code&gt; [...] &lt;/code&gt;</code> HTML tags, no HTML headers.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>This option does not work together with the <code>-r</code> option.</p>
</div></td>
</tr>
<tr>
<td>-v</td>
<td>--version</td>
<td><div class="example">
<div class="title">
Using <code>-v</code> to get the SAPI name and the version of PHP and Zend
</div>
<pre><code>$ php -v
PHP 5.3.1 (cli) (built: Dec 11 2009 19:55:07)
Copyright (c) 1997-2009 The PHP Group
Zend Engine v2.3.0, Copyright (c) 1998-2009 Zend Technologies
&#10;         </code></pre>
</div></td>
</tr>
<tr>
<td>-w</td>
<td>--strip</td>
<td><p>Display source with comments and whitespace stripped.</p>
<div class="note">
<div class="title">
&#10;</div>
<p>This option does not work together with the <code>-r</code> option.</p>
</div></td>
</tr>
<tr>
<td></td>
<td>--ini</td>
<td><p>Show configuration file names and scanned directories. Optionally, pass <code>--ini=diff</code> to show the differences between the loaded configuration files and the default configuration.</p>
<div class="example">
<div class="title">
<code>--ini</code> example
</div>
<pre role="shell"><code>$ php --ini
Configuration File (php.ini) Path: /usr/dev/php/5.2/lib
Loaded Configuration File:         /usr/dev/php/5.2/lib/php.ini
Scan for additional .ini files in: (none)
Additional .ini files parsed:      (none)
&#10;          </code></pre>
</div>
<div class="note">
<div class="title">
&#10;</div>
<p>The <code>--ini=diff</code> option is not available prior to PHP 8.5.0.</p>
</div></td>
</tr>
<tr>
<td>--rf</td>
<td>--rfunction</td>
<td><p>Show information about the given function or class method (e.g. number and name of the parameters).</p>
<p>This option is only available if PHP was compiled with <a href="#book.reflection">Reflection</a> support.</p>
<div class="example">
<div class="title">
basic <code>--rf</code> usage
</div>
<pre role="shell"><code>$ php --rf var_dump
Function [ &lt;internal&gt; public function var_dump ] {
&#10;  - Parameters [2] {
    Parameter #0 [ &lt;required&gt; $var ]
    Parameter #1 [ &lt;optional&gt; $... ]
  }
}
&#10;          </code></pre>
</div></td>
</tr>
<tr>
<td>--rc</td>
<td>--rclass</td>
<td><p>Show information about the given class (list of constants, properties and methods).</p>
<p>This option is only available if PHP was compiled with <a href="#book.reflection">Reflection</a> support.</p>
<div class="example">
<div class="title">
<code>--rc</code> example
</div>
<pre role="shell"><code>$ php --rc Directory
Class [ &lt;internal:standard&gt; class Directory ] {
&#10;  - Constants [0] {
  }
&#10;  - Static properties [0] {
  }
&#10;  - Static methods [0] {
  }
&#10;  - Properties [0] {
  }
&#10;  - Methods [3] {
    Method [ &lt;internal&gt; public method close ] {
    }
&#10;    Method [ &lt;internal&gt; public method rewind ] {
    }
&#10;    Method [ &lt;internal&gt; public method read ] {
    }
  }
}
&#10;          </code></pre>
</div></td>
</tr>
<tr>
<td>--re</td>
<td>--rextension</td>
<td><p>Show information about the given extension (list of <code>php.ini</code> options, defined functions, constants and classes).</p>
<p>This option is only available if PHP was compiled with <a href="#book.reflection">Reflection</a> support.</p>
<div class="example">
<div class="title">
<code>--re</code> example
</div>
<pre role="shell"><code>$ php --re json
Extension [ &lt;persistent&gt; extension #19 json version 1.2.1 ] {
&#10;  - Functions {
    Function [ &lt;internal&gt; function json_encode ] {
    }
    Function [ &lt;internal&gt; function json_decode ] {
    }
  }
}
&#10;          </code></pre>
</div></td>
</tr>
<tr>
<td>--rz</td>
<td>--rzendextension</td>
<td><p>Show the configuration information for the given Zend extension (the same information that is returned by <code>phpinfo</code>).</p></td>
</tr>
<tr>
<td>--ri</td>
<td>--rextinfo</td>
<td><p>Show the configuration information for the given extension (the same information that is returned by <code>phpinfo</code>). The core configuration information is available using "main" as extension name.</p>
<div class="example">
<div class="title">
<code>--ri</code> example
</div>
<pre role="shell"><code>$ php --ri date
&#10;date
&#10;date/time support =&gt; enabled
&quot;Olson&quot; Timezone Database Version =&gt; 2009.20
Timezone Database =&gt; internal
Default timezone =&gt; Europe/Oslo
&#10;Directive =&gt; Local Value =&gt; Master Value
date.timezone =&gt; Europe/Oslo =&gt; Europe/Oslo
date.default_latitude =&gt; 59.930972 =&gt; 59.930972
date.default_longitude =&gt; 10.776699 =&gt; 10.776699
date.sunset_zenith =&gt; 90.583333 =&gt; 90.583333
date.sunrise_zenith =&gt; 90.583333 =&gt; 90.583333
&#10;          </code></pre>
</div></td>
</tr>
</tbody>
</table>

> [!NOTE]
> Options `-rBRFEH`, `--ini` and `--r[fcezi]` are available only in CLI.

## Executing PHP files

There are three different ways of supplying the CLI SAPI with PHP code to be executed:

1.  Tell PHP to execute a certain file.

    <div class="informalexample">

        $ php my_script.php

        $ php -f my_script.php

              

    </div>

    Both ways (whether using the `-f` switch or not) execute the file `my_script.php`. Note that there is no restriction on which files can be executed; in particular, the filename is not required to have a `.php` extension.

2.  Pass the PHP code to execute directly on the command line.

    <div class="informalexample">

        $ php -r 'print_r(get_defined_constants());'

              

    </div>

    Special care has to be taken with regard to shell variable substitution and usage of quotes.

    > [!NOTE]
    > Read the example carefully: there are no beginning or ending tags! The `-r` switch simply does not need them, and using them will lead to a parse error.

3.  Provide the PHP code to execute via standard input (`stdin`).

    This gives the powerful ability to create PHP code dynamically and feed it to the binary, as shown in this (fictional) example:

    <div class="informalexample">

        $ some_application | some_filter | php | sort -u > final_output.txt

              

    </div>

You cannot combine any of the three ways to execute code.

As with every shell application, the PHP binary accepts a number of arguments; however, the PHP script can also receive further arguments. The number of arguments that can be passed to your script is not limited by PHP (and although the shell has a limit to the number of characters which can be passed, this is not in general likely to be hit). The arguments passed to the script are available in the global array `$argv`. The first index (zero) always contains the name of the script as called from the command line. Note that, if the code is executed in-line using the command line switch `-r`, the value of `$argv[0]` will be `"Standard input code"`; prior to PHP 7.2.0, it was a dash (`"-"`) instead. The same is true if the code is executed via a pipe from `STDIN`.

A second global variable, `$argc`, contains the number of elements in the `$argv` array (**not** the number of arguments passed to the script).

As long as the arguments to be passed to the script do not start with the `-` character, there's nothing special to watch out for. Passing an argument to the script which starts with a `-` will cause trouble because the PHP interpreter thinks it has to handle it itself, even before executing the script. To prevent this, use the argument list separator `--`. After this separator has been parsed by PHP, every following argument is passed untouched to the script.

<div class="informalexample">

    # This will not execute the given code but will show the PHP usage
    $ php -r 'var_dump($argv);' -h
    Usage: php [options] [-f] <file> [args...]
    [...]

    # This will pass the '-h' argument to the script and prevent PHP from showing its usage
    $ php -r 'var_dump($argv);' -- -h
    array(2) {
      [0]=>
      string(1) "-"
      [1]=>
      string(2) "-h"
    }

       

</div>

However, on Unix systems there's another way of using PHP for shell scripting: make the first line of the script start with `#!/usr/bin/php` (or whatever the path to your PHP CLI binary is if different). The rest of the file should contain normal PHP code within the usual PHP starting and end tags. Once the execution attributes of the file are set appropriately (e.g. `chmod +x test`), the script can be executed like any other shell or perl script:

<div class="example">

<div class="title">

Execute PHP script as shell script

</div>

```
#!/usr/bin/php
<?php
var_dump($argv);
?>

   
```

Assuming this file is named `test` in the current directory, it is now possible to do the following:

    $ chmod +x test
    $ ./test -h -- foo
    array(4) {
      [0]=>
      string(6) "./test"
      [1]=>
      string(2) "-h"
      [2]=>
      string(2) "--"
      [3]=>
      string(3) "foo"
    }

       

</div>

As can be seen, in this case no special care needs to be taken when passing parameters starting with `-`.

The PHP executable can be used to run PHP scripts absolutely independent of the web server. On Unix systems, the special `#!` (or "shebang") first line should be added to PHP scripts so that the system can automatically tell which program should run the script. On Windows platforms, it's possible to associate `php.exe` with the double click option of the `.php` extension, or a batch file can be created to run scripts through PHP. The special shebang first line for Unix does no harm on Windows (as it's formatted as a PHP comment), so cross platform programs can be written by including it. A simple example of writing a command line PHP program is shown below.

<div class="example">

<div class="title">

Script intended to be run from command line (script.php)

</div>

```
#!/usr/bin/php
<?php

if ($argc != 2 || in_array($argv[1], array('--help', '-help', '-h', '-?'))) {
?>

This is a command line PHP script with one option.

  Usage:
  <?php echo $argv[0]; ?> <option>

  <option> can be some word you would like
  to print out. With the --help, -help, -h,
  or -? options, you can get this help.

<?php
} else {
    echo $argv[1];
}
?>

    
```

</div>

The script above includes the Unix shebang first line to indicate that this file should be run by PHP. We are working with a CLI version here, so no HTTP headers will be output.

The program first checks that there is the required one argument (in addition to the script name, which is also counted). If not, or if the argument was `--help`, `-help`, `-h` or `-?`, the help message is printed out, using `$argv[0]` to dynamically print the script name as typed on the command line. Otherwise, the argument is echoed out exactly as received.

To run the above script on Unix, it must be made executable, and called simply as `script.php echothis` or `script.php -h`. On Windows, a batch file similar to the following can be created for this task:

<div class="example">

<div class="title">

Batch file to run a command line PHP script (script.bat)

</div>

```
@echo OFF
"C:\php\php.exe" script.php %*

    
```

</div>

Assuming the above program is named `script.php`, and the CLI `php.exe` is in `C:\php\php.exe`, this batch file will run it, passing on all appended options: `script.bat echothis` or `script.bat -h`.

See also the [Readline](#ref.readline) extension documentation for more functions which can be used to enhance command line applications in PHP.

On Windows, PHP can be configured to run without the need to supply the `C:\php\php.exe` or the `.php` extension, as described in [Command Line PHP on Microsoft Windows](#install.windows.commandline).

> [!NOTE]
> On Windows it is recommended to run PHP under an actual user account. When running under a network service certain operations will fail, because "No mapping between account names and security IDs was done".

## Input/output streams

The CLI SAPI defines a few constants for I/O streams to make programming for the command line a bit easier.

<table>
<caption>CLI specific Constants</caption>
<thead>
<tr>
<th>Constant</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>STDIN</code></td>
<td><p>An already opened stream to <code>stdin</code>. This saves opening it with</p>
<pre role="php"><code>&lt;?php
$stdin = fopen(&#39;php://stdin&#39;, &#39;r&#39;);
?&gt;
&#10;       </code></pre>
<p>If you want to read single line from <code>stdin</code>, you can use</p>
<pre role="php"><code>&lt;?php
$line = trim(fgets(STDIN)); // reads one line from STDIN
fscanf(STDIN, &quot;%d\n&quot;, $number); // reads number from STDIN
?&gt;
&#10;       </code></pre></td>
</tr>
<tr>
<td><code>STDOUT</code></td>
<td><p>An already opened stream to <code>stdout</code>. This saves opening it with</p>
<pre role="php"><code>&lt;?php
$stdout = fopen(&#39;php://stdout&#39;, &#39;w&#39;);
?&gt;
&#10;       </code></pre></td>
</tr>
<tr>
<td><code>STDERR</code></td>
<td><p>An already opened stream to <code>stderr</code>. This saves opening it with</p>
<pre role="php"><code>&lt;?php
$stderr = fopen(&#39;php://stderr&#39;, &#39;w&#39;);
?&gt;
&#10;         </code></pre></td>
</tr>
</tbody>
</table>

Given the above, you don't need to open e.g. a stream for `stderr` yourself but simply use the constant instead of the stream resource:

```
php -r 'fwrite(STDERR, "stderr\n");'

   
```

You do not need to explicitly close these streams, as they are closed automatically by PHP when your script ends.

> [!NOTE]
> These constants are not available if reading the PHP script from `stdin`.

## Interactive shell

The CLI SAPI provides an interactive shell using the `-a` option if PHP is compiled with the `--with-readline` option. As of PHP 7.1.0 the interactive shell is also available on Windows, if the [readline extension](#book.readline) is enabled.

Using the interactive shell you are able to type PHP code and have it executed directly.

<div class="example">

<div class="title">

Executing code using the interactive shell

</div>

```
$ php -a
Interactive shell

php > echo 5+8;
13
php > function addTwo($n)
php > {
php { return $n + 2;
php { }
php > var_dump(addtwo(2));
int(4)
php >

   
```

</div>

The interactive shell also features tab completion for functions, constants, class names, variables, static method calls and class constants.

<div class="example">

<div class="title">

Tab completion

</div>

Pressing the tab key twice when there are multiple possible completions will result in a list of these completions:

```
php > strp[TAB][TAB]
strpbrk   strpos    strptime  
php > strp

   
```

When there is only one possible completion, pressing tab once will complete the rest on the same line:

```
php > strpt[TAB]ime(

   
```

Completion will also work for names that have been defined during the current interactive shell session:

```
php > $fooThisIsAReallyLongVariableName = 42;
php > $foo[TAB]ThisIsAReallyLongVariableName

   
```

</div>

The interactive shell stores your history which can be accessed using the up and down keys. The history is saved in the `~/.php_history` file. As of PHP 8.4.0, the path to the history file can be set using the `PHP_HISTFILE` environment variable.

The CLI SAPI provides the `php.ini` settings `cli.pager` and `cli.prompt`. The `cli.pager` setting allows an external program (such as `less`) to act as a pager for the output instead of being displayed directly on the screen. The `cli.prompt` setting makes it possible to change the `php >` prompt.

It is also possible to set `php.ini` settings in the interactive shell using a shorthand notation.

<div class="example">

<div class="title">

Setting `php.ini` settings in the interactive shell

</div>

The `cli.prompt` setting:

```
php > #cli.prompt=hello world :> 
hello world :> 

   
```

Using backticks it is possible to have PHP code executed in the prompt:

```
php > #cli.prompt=`echo date('H:i:s');` php > 
15:49:35 php > echo 'hi';
hi
15:49:43 php > sleep(2);
15:49:45 php > 

   
```

Setting the pager to `less`:

```
php > #cli.pager=less
php > phpinfo();
(output displayed in less)
php > 

   
```

</div>

The `cli.prompt` setting supports a few escape sequences:

| Sequence | Description |
|----|----|
| `\e` | Used for adding colors to the prompt. An example could be `\e[032m\v \e[031m\b \e[34m\> \e[0m` |
| `\v` | The PHP version. |
| `\b` | Indicates which block PHP is in. For instance `/*` to indicate being inside a multi-line comment. The outer scope is denoted by `php`. |
| `\>` | Indicates the prompt character. By default this is `>`, but changes when the shell is inside an unterminated block or string. Possible characters are: `' " { ( >` |

`cli.prompt` escape sequences

> [!NOTE]
> Files included through [auto_prepend_file](#ini.auto-prepend-file) and [auto_append_file](#ini.auto-append-file) are parsed in this mode but with some restrictions - e.g. functions have to be defined before called.

### Interactive mode

If the readline extension is not available, prior to PHP 8.1.0, invoking the CLI SAPI with the `-a` option provided the interactive mode. In this mode, a complete PHP script is supposed to be given via STDIN, and after termination with <span class="keycombo"> +CTRL+ +D+ </span> (POSIX) or <span class="keycombo"> +CTRL+ +Z+ </span> followed by ENTER (Windows), this script is evaluated. This is basically the same as invoking the CLI SAPI without the `-a` option.

As of PHP 8.1.0, invoking the CLI SAPI with the `-a` option fails, if the readline extension is not available.

## Built-in web server

> [!WARNING]
> This web server is designed to aid application development. It may also be useful for testing purposes or for application demonstrations that are run in controlled environments. It is not intended to be a full-featured web server. It should not be used on a public network.

The CLI SAPI provides a built-in web server.

The web server runs only one single-threaded process, so PHP applications will stall if a request is blocked.

URI requests are served from the current working directory where PHP was started, unless the -t option is used to specify an explicit document root. If a URI request does not specify a file, then either index.php or index.html in the given directory are returned. If neither file exists, the lookup for index.php and index.html will be continued in the parent directory and so on until one is found or the document root has been reached. If an index.php or index.html is found, it is returned and \$\_SERVER\['PATH_INFO'\] is set to the trailing part of the URI. Otherwise a 404 response code is returned.

> [!NOTE]
> As of PHP 8.4.0, this index file lookup is performed even when the requested path looks like a file, i.e. its last path component contains a period, but cannot be located. Previously, such requests skipped the lookup and immediately returned a 404 response.

If a PHP file is given on the command line when the web server is started it is treated as a "router" script. The script is run at the start of each HTTP request. If this script returns `false`, then the requested resource is returned as-is. Otherwise the script's output is returned to the browser.

Standard MIME types are returned for files with extensions: `.3gp`, `.apk`, `.avi`, `.bmp`, `.css`, `.csv`, `.doc`, `.docx`, `.flac`, `.gif`, `.gz`, `.gzip`, `.htm`, `.html`, `.ics`, `.jpe`, `.jpeg`, `.jpg`, `.js`, `.kml`, `.kmz`, `.m4a`, `.mov`, `.mp3`, `.mp4`, `.mpeg`, `.mpg`, `.odp`, `.ods`, `.odt`, `.oga`, `.ogg`, `.ogv`, `.pdf`, `.png`, `.pps`, `.pptx`, `.qt`, `.svg`, `.swf`, `.tar`, `.text`, `.tif`, `.txt`, `.wav`, `.webm`, `.wmv`, `.xls`, `.xlsx`, `.xml`, `.xsl`, `.xsd`, `.zip` .

As of PHP 7.4.0, the built-in webserver can be configured to fork multiple workers in order to test code that requires multiple concurrent requests to the built-in webserver. Set the `PHP_CLI_SERVER_WORKERS` environment variable to the number of desired workers before starting the server.

> [!NOTE]
> Multiple workers are not supported on Windows.

> [!NOTE]
> For information on PHP commandline usage and options, run `php --help` or `man php`. Not all options will apply when running the web server.

> [!WARNING]
> This *experimental* feature is *not* intended for production usage. Generally, the built-in Web Server is *not* intended for production usage.

<div class="example">

<div class="title">

Starting the web server

</div>

```
$ cd ~/public_html
$ php -S localhost:8000

   
```

The terminal will show:

    PHP 5.4.0 Development Server started at Thu Jul 21 10:43:28 2011
    Listening on localhost:8000
    Document root is /home/me/public_html
    Press Ctrl-C to quit

       

After URI requests for http://localhost:8000/ and http://localhost:8000/myscript.html the terminal will show something similar to:

    PHP 5.4.0 Development Server started at Thu Jul 21 10:43:28 2011
    Listening on localhost:8000
    Document root is /home/me/public_html
    Press Ctrl-C to quit.
    [Thu Jul 21 10:48:48 2011] ::1:39144 GET /favicon.ico - Request read
    [Thu Jul 21 10:48:50 2011] ::1:39146 GET / - Request read
    [Thu Jul 21 10:48:50 2011] ::1:39147 GET /favicon.ico - Request read
    [Thu Jul 21 10:48:52 2011] ::1:39148 GET /myscript.html - Request read
    [Thu Jul 21 10:48:52 2011] ::1:39149 GET /favicon.ico - Request read

       

Note that prior to PHP 7.4.0, symlinked statical resources have not been accessible on Windows, unless the router script would handle these.

</div>

<div class="example">

<div class="title">

Starting with a specific document root directory

</div>

```
$ cd ~/public_html
$ php -S localhost:8000 -t foo/

   
```

The terminal will show:

    PHP 5.4.0 Development Server started at Thu Jul 21 10:50:26 2011
    Listening on localhost:8000
    Document root is /home/me/public_html/foo
    Press Ctrl-C to quit

       

</div>

<div class="example">

<div class="title">

Using a Router Script

</div>

In this example, requests for images will display them, but requests for HTML files will display "Welcome to PHP":

```
<?php
// router.php
if (preg_match('/\.(?:png|jpg|jpeg|gif)$/', $_SERVER["REQUEST_URI"])) {
    return false;    // serve the requested resource as-is.
} else { 
    echo "<p>Welcome to PHP</p>";
}
?>
   
```

```
$ php -S localhost:8000 router.php

   
```

</div>

<div class="example">

<div class="title">

Checking for CLI Web Server Use

</div>

To reuse a framework router script during development with the CLI web server and later also with a production web server:

```
<?php
// router.php
if (php_sapi_name() == 'cli-server') {
    /* route static assets and return false */
}
/* go on with normal index.php operations */
?>
   
```

```
$ php -S localhost:8000 router.php

   
```

</div>

<div class="example">

<div class="title">

Handling Unsupported File Types

</div>

If you need to serve a static resource whose MIME type is not handled by the CLI web server, use:

```
<?php
// router.php
$path = pathinfo($_SERVER["SCRIPT_FILENAME"]);
if ($path["extension"] == "el") {
    header("Content-Type: text/x-script.elisp");
    readfile($_SERVER["SCRIPT_FILENAME"]);
}
else {
    return FALSE;
}
?>
   
```

```
$ php -S localhost:8000 router.php

   
```

</div>

<div class="example">

<div class="title">

Accessing the CLI Web Server From Remote Machines

</div>

You can make the web server accessible on port 8000 to any interface with:

```
$ php -S 0.0.0.0:8000

   
```

> [!WARNING]
> The built-in Web Server should not be used on a public network.

</div>

## INI settings

| Name                                      | Default | Changeable | Changelog |
|-------------------------------------------|---------|------------|-----------|
| [cli_server.color](#ini.cli-server.color) | "0"     | `INI_ALL`  |           |

CLI SAPI Configuration Options

`cli_server.color` `bool`  
Enable the built-in development web server to use ANSI color coding in terminal output.
