<!-- Source: PHP Documentation, php/doc-en, faq/com.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# PHP and COM

PHP can be used to access COM and DCOM objects on Win32 platforms.

**Q:** I have built a DLL to calculate something. Is there any way to run this DLL under PHP?

**A:** If this is a simple DLL there is no way yet to run it from PHP. If the DLL contains a COM server you may be able to access it if it implements the IDispatch interface.

**Q:** What does 'Unsupported variant type: xxxx (0xxxxx)' mean?

**A:** There are dozens of VARIANT types and combinations of them. Most of them are already supported but a few still have to be implemented. Arrays are not completely supported. Only single-dimensional, indexed-only arrays can be passed between PHP and COM. If you find other types that aren't supported, please report them as a bug (if not already reported) and provide as much information as available.

**Q:** Is it possible to manipulate visual objects in PHP?

**A:** Generally it is, but as PHP is mostly used as a web scripting language it runs in the web server's context, thus visual objects will never appear on the server's desktop. If you use PHP for application scripting e.g. in conjunction with PHP-GTK there is no limitation in accessing and manipulating visual objects through COM.

**Q:** Can I store a COM object in a session?

**A:** No, you can't. COM instances are treated as resources and therefore they are only available in a single script's context.

**Q:** How can I trap COM errors?

**A:** The COM extension throws `com_exception` exceptions, which you can catch and then inspect the `code` member to determine what to do next.

**Q:** Can I generate DLL files from PHP scripts like I can in Perl?

**A:** No, unfortunately there is no such tool available for PHP.

**Q:** What does 'Unable to obtain IDispatch interface for CLSID {xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}' mean?

**A:** This error can have multiple reasons:

- the CLSID is wrong

- the requested DLL is missing

- the requested component doesn't implement the IDispatch interface

**Q:** How can I run a COM object from remote server?

**A:** Exactly like you run local objects. You only have to pass the IP of the remote machine as the second parameter to the COM constructor.

Make sure that you have set [com.allow_dcom](#ini.com.allow-dcom)`=``true` in your `php.ini`.

**Q:** I get 'DCOM is disabled in C:\path...\scriptname.php on line 6', what can I do?

**A:** Edit your `php.ini` and set [com.allow_dcom](#ini.com.allow-dcom)`=``true`.

**Q:** Is it possible to load/manipulate an ActiveX object in a page with PHP?

**A:** This has nothing to do with PHP. ActiveX objects are loaded on the client side if they are requested by the HTML document. There is no relation to the PHP script and therefore there is no direct server side interaction possible.

**Q:** Is it possible to get a running instance of a component?

**A:** This is possible with the help of monikers. If you want to get multiple references to the same word instance you can create that instance like shown:

```
<?php
$word = new COM("C:\docs\word.doc");
?>

     
```

This will create a new instance if there is no running instance available or it will return a handle to the running instance, if available.

**Q:** Is there a way to handle an event sent from a COM object?

**A:** You can define an event sink and bind it using `com_event_sink`. You can use `com_print_typeinfo` to have PHP generate a skeleton for the event sink class.

**Q:** I'm having problems when trying to invoke a method of a COM object which exposes more than one interface. What can I do?

**A:** The answer is as simple as it is unsatisfying. We don't know exactly but we think you can do nothing.

**Q:** So PHP works with COM, how about COM+?

**A:** COM+ extends COM by a framework for managing components through MTS and MSMQ but there is nothing special that PHP has to support to use such components.

**Q:** If PHP can manipulate COM objects, can we imagine to use MTS to manage components' resources, in conjunction with PHP?

**A:** PHP itself doesn't handle transactions yet. Thus if an error occurs no rollback is initiated. If you use components that support transactions you will have to implement the transaction management yourself.
