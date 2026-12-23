"""Utility functions for FreeScout API."""

import re


def strip_email_quotes(html: str) -> str:
    """Strip quoted email history from HTML body.
    
    Removes common patterns for quoted replies:
    - FreeScout reply markers (fsReplyAbove divs)
    - "On [date], [person] wrote:" patterns
    - Email signature separators (--)
    - Outlook-style "From:/Sent:/To:" headers
    - Blockquotes
    
    Args:
        html: HTML body content from a thread.
        
    Returns:
        HTML with quoted content removed.
    """
    if not html:
        return html
    
    # Remove FreeScout's reply marker divs and everything after
    # These look like: <div id="fsReplyAbove..." ...>
    html = re.sub(r'<div[^>]*(?:id|class)=["\']fsReplyAbove[^"\']*["\'][^>]*>.*', '', html, flags=re.DOTALL | re.IGNORECASE)
    
    # Remove blockquotes (common for quoted replies)
    html = re.sub(r'<blockquote[^>]*>.*?</blockquote>', '', html, flags=re.DOTALL | re.IGNORECASE)
    
    # Remove "On ... wrote:" patterns and everything after
    html = re.sub(r'On\s+\w+,\s+\w+\s+\d+,\s+\d+.*?wrote:.*', '', html, flags=re.DOTALL | re.IGNORECASE)
    
    # Remove Outlook-style headers (From: / Sent: / To: / Subject:)
    html = re.sub(r'<div[^>]*>[\s\S]*?From:[\s\S]*?Sent:[\s\S]*?To:.*', '', html, flags=re.DOTALL | re.IGNORECASE)
    
    # Remove signature separator and everything after
    html = re.sub(r'<span[^>]*>--<br[^>]*>.*', '', html, flags=re.DOTALL)
    
    # Remove horizontal rule dividers that often precede quotes
    html = re.sub(r'<div[^>]*style="[^"]*border-bottom[^"]*"[^>]*>.*?</div>\s*<div[^>]*style="[^"]*height:\s*15px[^"]*"[^>]*>.*', '', html, flags=re.DOTALL)
    
    return html


def clean_thread_body(html: str, strip_quotes: bool = True) -> str:
    """Clean thread body content.
    
    Args:
        html: HTML body content from a thread.
        strip_quotes: If True, remove quoted email history, unless that would
            leave no text at all.
        
    Returns:
        Cleaned content (still HTML).
    """
    if not html:
        return html
    
    result = html
    if strip_quotes:
        result = strip_email_quotes(result)
        # A forwarded email can be nothing but "quoted" text: keep it whole.
        if not re.sub(r"<[^>]+>|&nbsp;|\s", "", result):
            result = html
    
    return result.strip()
