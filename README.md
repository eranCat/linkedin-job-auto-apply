# linkedin-job-auto-apply

An automated job application bot that runs on GitHub Actions to search and apply to Full Stack Developer positions on LinkedIn matching your criteria.

## Features

- **Automated Job Search**: Searches LinkedIn, Indeed, AllJobs, Drushim, JobMaster, and Gotfriends
- **Intelligent Matching**: Applies only to jobs with 85%+ match score based on tech stack and location
- **Auto-Apply**: Uses LinkedIn Easy Apply for quick applications
- **Tracking**: Maintains Google Sheets log of all applications
- **Cloud Execution**: Runs daily on GitHub Actions without local setup
- **Private Repository**: Secure credential management using GitHub Secrets

## Tech Stack Requirements

The bot looks for positions requiring:
- **React.js**
- **TypeScript**
- **Backend**: Python/FastAPI OR Node.js
- **All three required** for a match
- **Location**: Tel Aviv District + 30km radius
- **Experience**: Entry-level (0-2 years)
- **Match Threshold**: 85% minimum
- **Excludes**: Training/bootcamp programs

## Setup Instructions

### 1. Prerequisites
- GitHub account (used for GitHub Actions)
- LinkedIn credentials (email and password)
- Google Sheet (for tracking applications)

### 2. GitHub Secrets Configuration

Store your credentials securely in GitHub:

1. Go to repository **Settings** → **Secrets and variables** → **Actions**
2. Add the following secrets:
   - `LINKEDIN_EMAIL`: Your LinkedIn email
   - `LINKEDIN_PASSWORD`: Your LinkedIn password
   - `GOOGLE_SHEET_ID`: Your Google Sheets document ID

### 3. Enable GitHub Actions

1. Go to **Actions** tab
2. Enable workflows
3. The bot will run automatically daily at **8:00 AM IST**

### 4. Manual Trigger

To run the bot manually:
1. Go to **Actions** → **LinkedIn Job Bot**
2. Click **Run workflow**
3. Select **main** branch
4. Click **Run workflow**

## Application Behavior

- **Auto-Apply Only**: Uses Easy Apply button exclusively
- **No Company Follow**: Automatically unchecks "Follow Company" option
- **Application Limit**: Maximum 5 applications per run for safety
- **Status Tracking**: Updates Google Sheet with "Applied" status
- **Duplicate Prevention**: Checks previous applications to avoid duplicates
- **Error Handling**: Continues to next job on any errors

## Configuration

### Daily Schedule

The workflow runs automatically:
- **Time**: 8:00 AM IST (2:30 AM UTC)
- **Frequency**: Daily
- **File**: `.github/workflows/job-bot.yml`

To modify the schedule, edit the `cron` expression in the workflow file.

## Job Matching Criteria

The bot scores jobs based on:
- React mentioned: 25 points
- TypeScript mentioned: 25 points
- Python/Node.js mentioned: 25 points
- Location within Tel Aviv +30km: 15 points
- Entry-level position: 10 points
- **Total required**: 85 points (85%)

## Troubleshooting

### Bot doesn't find jobs
- Check if GitHub Secrets are configured correctly
- Verify LinkedIn login credentials
- Check workflow logs in **Actions** tab for errors

### Applications not tracked
- Verify Google Sheets credentials
- Check if sheet format matches expected columns
- Review bot logs for sheet update errors

### Authentication failures
- LinkedIn credentials may have changed
- LinkedIn may require verification - complete pending security checks
- Refresh credentials in GitHub Secrets

## Workflow Logs

Monitor bot execution:
1. Go to **Actions** → **LinkedIn Job Bot**
2. Select a workflow run
3. Click **run-bot** job
4. Scroll to see detailed logs and application summary

## Important Notes

- **Security**: Credentials are stored as encrypted secrets in GitHub
- **Rate Limiting**: 5 applications per run prevents LinkedIn blocking
- **Privacy**: This is a private repository - credentials are not exposed
- **Compliance**: Only applies to positions matching your criteria

## File Structure

```
.
├─ .github/workflows/
│   └─ job-bot.yml          # GitHub Actions workflow configuration
├─ job_bot.py               # Main bot script
├─ requirements.txt         # Python dependencies
└─ README.md               # This file
```

## License

This project is provided as-is for personal use.

## Support

For issues or questions:
1. Check workflow logs in **Actions** tab
2. Review error messages in bot output
3. Verify GitHub Secrets configuration

---

**Status**: ✅ Production Ready
**Last Updated**: 2025-01-15
**Automation**: GitHub Actions Daily at 8:00 AM IST
