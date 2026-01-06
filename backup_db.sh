BACKUP_DIR="/home/ec2-user/local/backups"
DB_FILE="/home/ec2-user/local/database.db" 
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
NEW_BACKUP_NAME="db_backup_$TIMESTAMP.db"

cp $DB_FILE $BACKUP_DIR/$NEW_BACKUP_NAME

echo "Backup created: $NEW_BACKUP_NAME" >> $BACKUP_DIR/backup_log.txt

find $BACKUP_DIR -name "db_backup_*" -mtime +7 -exec rm {} \;
aws s3 sync /home/ec2-user/local/backups/ s3://daksh-backup-2026/
