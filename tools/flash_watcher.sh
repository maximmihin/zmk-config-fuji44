#!/usr/bin/env bash
# Ждёт появления UF2-диска (бутлоадер nice!nano) и заливает на него прошивку.
# Использование: tools/flash_watcher.sh <файл.uf2> [таймаут_сек, по умолчанию 900]
#
# Запускать в фоне (background). Диск может не смонтироваться автоматически —
# тогда монтируем через udisksctl сами. Ошибка cp в конце — нормально:
# контроллер перезагружается прямо во время записи.
set -u
UF2="${1:?укажи .uf2 файл}"
TMO="${2:-900}"
DEST=""
for i in $(seq 1 "$TMO"); do
  for d in /media/$USER/*/ /run/media/$USER/*/; do
    if [ -d "$d" ] && [ -f "${d}INFO_UF2.TXT" ]; then DEST="${d%/}"; break; fi
  done
  [ -n "$DEST" ] && break
  DEV=$(lsblk -o NAME,TRAN,TYPE,MOUNTPOINTS -rno NAME,TRAN,TYPE,MOUNTPOINTS \
        | awk '$2=="usb" && $3=="disk" && $4=="" {print "/dev/"$1; exit}')
  if [ -n "$DEV" ] && [ -b "$DEV" ]; then
    udisksctl mount -b "$DEV" --no-user-interaction 2>/dev/null
    sleep 1
    M=$(lsblk -rno MOUNTPOINTS "$DEV" 2>/dev/null | grep . | head -1)
    if [ -n "$M" ] && [ -f "$M/INFO_UF2.TXT" ]; then DEST="$M"; break; fi
  fi
  sleep 1
done
if [ -z "$DEST" ]; then echo "TIMEOUT: UF2-диск не появился за $TMO сек"; exit 1; fi
echo "UF2 drive: $DEST"
head -4 "${DEST}/INFO_UF2.TXT"
cp "$UF2" "$DEST/" && echo "COPY OK" || echo "COPY exit=$? (обычно нормально — девайс перезагружается во время записи)"
sync
sleep 6
lsusb | grep 1d50 || echo "ZMK в USB не видно (перезагрузка — норм)"
