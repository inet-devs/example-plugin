FONT_STYLE = "font-family: 'Inter', 'Segoe UI', -apple-system, BlinkMacSystemFont, Arial, sans-serif;"

def render_card(status: str, subtitle: str) -> dict:
    html = f"""
    <table width='100%' cellspacing='0' cellpadding='0' style="{FONT_STYLE}">
        <tr>
            <td valign='middle'>
                <div style='font-size: 32px; font-weight: 500; color: #111111; line-height: 110%;'>{status}</div>
                <div style='font-size: 13px; color: #666666; margin-top: 4px;'>{subtitle}</div>
            </td>
        </tr>
    </table>
    """
    return {
        "title": "Example Plugin",
        "html": html,
        "speak": f"{status}. {subtitle}"
    }